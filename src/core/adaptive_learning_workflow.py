from langgraph.graph import StateGraph, END
from langgraph.checkpoint.memory import MemorySaver
from typing import Dict, Any, List, Optional
import uuid
from datetime import datetime
from .models import UserProgress, Lesson, Assessment, TestResult
from .content_manager import ContentManager
# from .dynamic_content_manager import DynamicContentManager


from .assessment_system import AssessmentSystem
from .llm_service import GoogleLLMService
from pydantic import BaseModel

class AdaptiveLearningState(BaseModel):
    """State for adaptive learning workflow"""
    user_id: str
    subject: str = "Python"
    current_lesson: Optional[Lesson] = None
    user_progress: Optional[UserProgress] = None
    test_result: Optional[TestResult] = None
    next_lesson: Optional[Lesson] = None
    difficulty_adjustment: Optional[Dict[str, Any]] = None
    messages: List[Dict[str, Any]] = []
    metadata: Dict[str, Any] = {}

class AdaptiveLearningWorkflow:
    """LangGraph workflow for adaptive learning"""
    
    def __init__(self):
        self.content_manager = ContentManager()
        # self.content_manager = DynamicContentManager(self.llm_service)
        self.assessment_system = AssessmentSystem()
        self.llm_service = GoogleLLMService()
        self.memory = MemorySaver()
        self.workflow = self._create_workflow()
    
    def _create_workflow(self) -> StateGraph:
        """Create the adaptive learning workflow"""
        
        workflow = StateGraph(AdaptiveLearningState)
        
        # Add nodes
        workflow.add_node("initialize_learning", self._initialize_learning)
        workflow.add_node("present_lesson", self._present_lesson)
        workflow.add_node("conduct_assessment", self._conduct_assessment)
        workflow.add_node("evaluate_performance", self._evaluate_performance)
        workflow.add_node("adjust_difficulty", self._adjust_difficulty)
        workflow.add_node("recommend_next", self._recommend_next)
        
        # Set entry point
        workflow.set_entry_point("initialize_learning")
        
        # Add edges
        workflow.add_edge("initialize_learning", "present_lesson")
        workflow.add_edge("present_lesson", "conduct_assessment")
        workflow.add_edge("conduct_assessment", "evaluate_performance")
        workflow.add_edge("evaluate_performance", "adjust_difficulty")
        workflow.add_edge("adjust_difficulty", "recommend_next")
        workflow.add_edge("recommend_next", END)
        
        return workflow.compile(checkpointer=self.memory)
    
    async def _initialize_learning(self, state: AdaptiveLearningState) -> AdaptiveLearningState:
        """Initialize the learning session"""
        try:
            # Get learning path
            learning_path = await self.content_manager.get_learning_path()
            
            # Initialize or get user progress
            if not state.user_progress:
                state.user_progress = UserProgress(
                    user_id=state.user_id,
                    subject=state.subject,
                    current_lesson=0,
                    current_difficulty="easy"
                )
            
            # Get first lesson
            if state.user_progress.current_lesson < len(learning_path.lessons):
                state.current_lesson = learning_path.lessons[state.user_progress.current_lesson]
            
            state.metadata["learning_path"] = learning_path.subject
            state.metadata["total_lessons"] = len(learning_path.lessons)
            
            return state
            
        except Exception as e:
            state.metadata["error"] = str(e)
            return state
    
    async def _present_lesson(self, state: AdaptiveLearningState) -> AdaptiveLearningState:
        """Present the current lesson to the user"""
        try:
            if state.current_lesson:
                lesson_content = f"""
# {state.current_lesson.title}

**Difficulty:** {state.current_lesson.difficulty}
**Duration:** {state.current_lesson.duration} minutes

{state.current_lesson.content}

**Ready for the test?** Let me know when you want to take the assessment.
                """
                
                # Add lesson to messages
                state.messages.append({
                    "role": "assistant",
                    "content": lesson_content,
                    "timestamp": datetime.now()
                })
                
                state.metadata["lesson_presented"] = True
                state.metadata["lesson_id"] = state.current_lesson.id
            
            return state
            
        except Exception as e:
            state.metadata["error"] = str(e)
            return state
    
    async def _conduct_assessment(self, state: AdaptiveLearningState) -> AdaptiveLearningState:
        """Conduct the assessment for the current lesson"""
        try:
            if state.current_lesson:
                # Get assessment for this lesson
                assessment =  await self.content_manager.get_assessment(state.current_lesson.id)
                
                if assessment:
                    # Create assessment message
                    assessment_content = f"""
# Assessment for: {state.current_lesson.title}

**Instructions:** Answer the following questions. Take your time and be thorough.

"""
                    
                    for i, question in enumerate(assessment.questions, 1):
                        assessment_content += f"{i}. {question}\n\n"
                    
                    assessment_content += "**Please provide your answers:**"
                    
                    state.messages.append({
                        "role": "assistant", 
                        "content": assessment_content,
                        "timestamp": datetime.now()
                    })
                    
                    state.metadata["assessment_ready"] = True
                    state.metadata["assessment_id"] = assessment.id
                    state.metadata["questions"] = assessment.questions
                    state.metadata["correct_answers"] = assessment.answers
            
            return state
            
        except Exception as e:
            state.metadata["error"] = str(e)
            return state
    
    async def _evaluate_performance(self, state: AdaptiveLearningState) -> AdaptiveLearningState:
        """Evaluate user's performance on the assessment"""
        try:
            # This would normally get user answers from the conversation
            # For demo purposes, we'll simulate some answers
            if "assessment_id" in state.metadata:
                assessment = self.content_manager.get_assessment(state.current_lesson.id)
                
                # Simulate user answers (in real app, get from user input)
                simulated_answers = [
                    "A container for storing data values",
                    "age = 25", 
                    "float",
                    "bool",
                    "type() function"
                ]
                
                # Grade the assessment
                test_result = self.assessment_system.grade_assessment(
                    assessment, simulated_answers, state.user_id
                )
                
                state.test_result = test_result
                state.metadata["assessment_graded"] = True
                state.metadata["score"] = test_result.score
                state.metadata["passed"] = test_result.passed
            
            return state
            
        except Exception as e:
            state.metadata["error"] = str(e)
            return state
    
    async def _adjust_difficulty(self, state: AdaptiveLearningState) -> AdaptiveLearningState:
        """Adjust difficulty based on performance"""
        try:
            if state.test_result:
                # Get adaptive recommendation
                recommendation = self.assessment_system.get_adaptive_recommendation(
                    state.test_result.score,
                    state.user_progress.current_difficulty
                )
                
                # Update user progress
                if recommendation["action"] == "increase_difficulty":
                    state.user_progress.current_difficulty = recommendation["new_difficulty"]
                elif recommendation["action"] == "decrease_difficulty":
                    state.user_progress.current_difficulty = recommendation["new_difficulty"]
                
                state.difficulty_adjustment = recommendation
                state.metadata["difficulty_adjusted"] = True
                state.metadata["new_difficulty"] = state.user_progress.current_difficulty
            
            return state
            
        except Exception as e:
            state.metadata["error"] = str(e)
            return state
    
    async def _recommend_next(self, state: AdaptiveLearningState) -> AdaptiveLearningState:
        """Recommend next steps based on performance"""
        try:
            if state.test_result and state.test_result.passed:
                # Move to next lesson
                next_lesson_index = state.user_progress.current_lesson + 1
                learning_path = self.content_manager.get_learning_path()
                
                if next_lesson_index < len(learning_path.lessons):
                    state.next_lesson = learning_path.lessons[next_lesson_index]
                    state.user_progress.current_lesson = next_lesson_index
                    state.user_progress.completed_lessons.append(state.current_lesson.id)
                    
                    recommendation = f"""
# Great job! You passed the assessment with a score of {state.test_result.score}%

**Next Lesson:** {state.next_lesson.title}
**Difficulty:** {state.next_lesson.difficulty}
**Duration:** {state.next_lesson.duration} minutes

You're making excellent progress! Ready to continue?
                    """
                else:
                    recommendation = """
# Congratulations! 🎉

You've completed the Python learning path! You now have a solid foundation in Python programming.

**What's next?**
- Practice with real projects
- Explore more advanced topics
- Build your own applications

Great work on your learning journey!
                    """
            else:
                # Recommend review or retry
                recommendation = f"""
# Assessment Score: {state.test_result.score}%

{state.difficulty_adjustment['message']}

**Recommendation:** Review the lesson content and practice the concepts before retaking the assessment.

**Practice Questions:**
"""
                
                # Add practice questions
                practice_questions = self.assessment_system.create_practice_questions(
                    state.current_lesson.content,
                    state.user_progress.current_difficulty
                )
                
                for i, question in enumerate(practice_questions, 1):
                    recommendation += f"{i}. {question}\n"
                
                recommendation += "\nTake your time to understand the concepts!"
            
            state.messages.append({
                "role": "assistant",
                "content": recommendation,
                "timestamp": datetime.now()
            })
            
            state.metadata["recommendation_given"] = True
            
            return state
            
        except Exception as e:
            state.metadata["error"] = str(e)
            return state
    
    async def start_learning(self, user_id: str, subject: str = "Python") -> Dict[str, Any]:
        """Start a learning session"""
        try:
            # Create initial state
            initial_state = AdaptiveLearningState(user_id=user_id, subject=subject)
            
            # Run the workflow
            config = {"configurable": {"thread_id": user_id}}
            result = await self.workflow.ainvoke(initial_state, config)
            
            return {
                "user_id": user_id,
                "subject": subject,
                "current_lesson": result["current_lesson"].title if result.get("current_lesson") else None,
                "test_result": {
                    "score": result["test_result"].score,
                    "passed": result["test_result"].passed
                } if result.get("test_result") else None,
                "next_lesson": result["next_lesson"].title if result.get("next_lesson") else None,
                "difficulty_adjustment": result.get("difficulty_adjustment"),
                "messages": result.get("messages", []),
                "metadata": result.get("metadata", {}),
                "success": True
            }
            
        except Exception as e:
            return {
                "user_id": user_id,
                "subject": subject,
                "error": str(e),
                "success": False
            }
    
    def get_workflow_info(self) -> Dict[str, Any]:
        """Get information about the workflow"""
        return {
            "workflow_type": "Adaptive Learning",
            "nodes": [
                "initialize_learning",
                "present_lesson", 
                "conduct_assessment",
                "evaluate_performance",
                "adjust_difficulty",
                "recommend_next"
            ],
            "subjects_available": ["Python"],
            "adaptive_features": [
                "Difficulty adjustment based on performance",
                "Personalized lesson recommendations",
                "Progress tracking",
                "Practice question generation"
            ]
        }
