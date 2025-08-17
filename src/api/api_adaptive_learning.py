from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional, Dict, Any
import asyncio
from src.core import AdaptiveLearningWorkflow, ContentManager, AssessmentSystem

app = FastAPI(
    title="Adaptive Learning API",
    description="AI-powered adaptive learning system for Python programming",
    version="1.0.0"
)

# Initialize components
workflow = AdaptiveLearningWorkflow()
content_manager = ContentManager()
assessment_system = AssessmentSystem()

class LearningRequest(BaseModel):
    user_id: str
    subject: str = "Python"

class AssessmentRequest(BaseModel):
    user_id: str
    lesson_id: str
    answers: List[str]

class ProgressRequest(BaseModel):
    user_id: str
    subject: str = "Python"

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Adaptive Learning API",
        "version": "1.0.0",
        "status": "running"
    }

@app.get("/info")
async def get_system_info():
    """Get system information"""
    return workflow.get_workflow_info()

@app.get("/subjects")
async def get_available_subjects():
    """Get available learning subjects"""
    return {
        "subjects": ["Python"],
        "default": "Python"
    }

@app.get("/learning-path/{subject}")
async def get_learning_path(subject: str):
    """Get learning path for a subject"""
    try:
        if subject.lower() == "python":
            learning_path = content_manager.get_learning_path()
            return {
                "subject": learning_path.subject,
                "total_lessons": len(learning_path.lessons),
                "lessons": [
                    {
                        "id": lesson.id,
                        "title": lesson.title,
                        "difficulty": lesson.difficulty,
                        "duration": lesson.duration,
                        "order": lesson.order
                    }
                    for lesson in learning_path.lessons
                ]
            }
        else:
            raise HTTPException(status_code=404, detail=f"Subject '{subject}' not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/lesson/{lesson_id}")
async def get_lesson(lesson_id: str):
    """Get a specific lesson"""
    try:
        lesson = content_manager.get_lesson(lesson_id)
        if lesson:
            return {
                "id": lesson.id,
                "title": lesson.title,
                "content": lesson.content,
                "difficulty": lesson.difficulty,
                "duration": lesson.duration,
                "order": lesson.order
            }
        else:
            raise HTTPException(status_code=404, detail="Lesson not found")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/assessment/{lesson_id}")
async def get_assessment(lesson_id: str):
    """Get assessment for a lesson"""
    try:
        assessment = content_manager.get_assessment(lesson_id)
        if assessment:
            return {
                "id": assessment.id,
                "lesson_id": assessment.lesson_id,
                "questions": assessment.questions,
                "passing_score": assessment.passing_score
            }
        else:
            raise HTTPException(status_code=404, detail="Assessment not found")
    except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))

@app.post("/start-learning")
async def start_learning(request: LearningRequest):
    """Start a learning session"""
    try:
        result = await workflow.start_learning(request.user_id, request.subject)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/submit-assessment")
async def submit_assessment(request: AssessmentRequest):
    """Submit assessment answers and get results"""
    try:
        # Get the assessment
        assessment = content_manager.get_assessment(request.lesson_id)
        if not assessment:
            raise HTTPException(status_code=404, detail="Assessment not found")
        
        # Grade the assessment
        test_result = assessment_system.grade_assessment(
            assessment, request.answers, request.user_id
        )
        
        # Get adaptive recommendation
        recommendation = assessment_system.get_adaptive_recommendation(
            test_result.score, "medium"  # Default difficulty
        )
        
        return {
            "user_id": request.user_id,
            "lesson_id": request.lesson_id,
            "test_result": {
                "score": test_result.score,
                "passed": test_result.passed,
                "completed_at": test_result.completed_at
            },
            "adaptive_recommendation": recommendation,
            "feedback": assessment_system._generate_feedback(
                test_result.score, assessment.passing_score
            )
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/practice-questions/{lesson_id}")
async def get_practice_questions(lesson_id: str, difficulty: str = "medium"):
    """Get practice questions for a lesson"""
    try:
        lesson = content_manager.get_lesson(lesson_id)
        if not lesson:
            raise HTTPException(status_code=404, detail="Lesson not found")
        
        questions = assessment_system.create_practice_questions(
            lesson.content, difficulty
        )
        
        return {
            "lesson_id": lesson_id,
            "difficulty": difficulty,
            "questions": questions
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "components": {
            "workflow": "running",
            "content_manager": "running",
            "assessment_system": "running"
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
