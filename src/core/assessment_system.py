from .models import Assessment, TestResult
from typing import List, Dict, Any
import re
from datetime import datetime

class AssessmentSystem:
    """Simple assessment system for grading tests"""
    
    def __init__(self):
        pass
    
    def grade_assessment(self, assessment: Assessment, user_answers: List[str], user_id: str) -> TestResult:
        """Grade an assessment and return results"""
        
        score = 0
        total_questions = len(assessment.questions)
        
        # Simple grading - check if answer contains key concepts
        for i, (question, correct_answer) in enumerate(zip(assessment.questions, assessment.answers)):
            if self._check_answer(user_answers[i], correct_answer):
                score += 1
        
        # Calculate percentage score
        percentage_score = int((score / total_questions) * 100)
        passed = percentage_score >= assessment.passing_score
        
        # Generate feedback
        feedback = self._generate_feedback(percentage_score, assessment.passing_score)
        
        return TestResult(
            user_id=user_id,
            assessment_id=assessment.id,
            score=percentage_score,
            passed=passed,
            completed_at=datetime.now()
        )
    
    def _check_answer(self, user_answer: str, correct_answer: str) -> bool:
        """Check if user answer is correct (simple keyword matching)"""
        if not user_answer:
            return False
        
        # Convert to lowercase for comparison
        user_lower = user_answer.lower().strip()
        correct_lower = correct_answer.lower().strip()
        
        # Exact match
        if user_lower == correct_lower:
            return True
        
        # Check if user answer contains key concepts from correct answer
        key_words = correct_lower.split()
        if len(key_words) <= 2:
            # For short answers, require exact match
            return False
        
        # For longer answers, check if key concepts are present
        key_concepts = [word for word in key_words if len(word) > 3]  # Words longer than 3 chars
        if not key_concepts:
            return False
        
        matches = sum(1 for concept in key_concepts if concept in user_lower)
        return matches >= len(key_concepts) * 0.7  # 70% of key concepts must match
    
    def _generate_feedback(self, score: int, passing_score: int) -> str:
        """Generate feedback based on score"""
        if score >= 90:
            return "Excellent! You have a strong understanding of this topic."
        elif score >= 80:
            return "Great job! You understand most of the concepts well."
        elif score >= 70:
            return "Good work! You have a solid foundation but could review some areas."
        elif score >= 60:
            return "You're on the right track! Consider reviewing the material before moving on."
        else:
            return "Keep practicing! Review the lesson content and try again."
    
    def get_adaptive_recommendation(self, score: int, current_difficulty: str) -> Dict[str, Any]:
        """Provide adaptive recommendations based on test score"""
        
        if score >= 90:
            if current_difficulty == "easy":
                return {
                    "action": "increase_difficulty",
                    "new_difficulty": "medium",
                    "message": "Great performance! You're ready for more challenging content."
                }
            elif current_difficulty == "medium":
                return {
                    "action": "increase_difficulty", 
                    "new_difficulty": "hard",
                    "message": "Excellent! You're ready for advanced concepts."
                }
            else:
                return {
                    "action": "maintain_difficulty",
                    "message": "Outstanding! Keep up the great work at this level."
                }
        
        elif score >= 70:
            return {
                "action": "maintain_difficulty",
                "message": "Good performance! Continue at this difficulty level."
            }
        
        else:
            if current_difficulty == "hard":
                return {
                    "action": "decrease_difficulty",
                    "new_difficulty": "medium",
                    "message": "Let's review some foundational concepts first."
                }
            elif current_difficulty == "medium":
                return {
                    "action": "decrease_difficulty",
                    "new_difficulty": "easy",
                    "message": "Let's go back to basics and build up from there."
                }
            else:
                return {
                    "action": "maintain_difficulty",
                    "message": "Keep practicing the fundamentals."
                }
    
    def create_practice_questions(self, lesson_content: str, difficulty: str) -> List[str]:
        """Generate practice questions based on lesson content"""
        # Simple question generation based on content
        questions = []
        
        if "variable" in lesson_content.lower():
            questions.append("What is a variable and how do you create one?")
        
        if "loop" in lesson_content.lower():
            questions.append("Explain the difference between for and while loops.")
        
        if "function" in lesson_content.lower():
            questions.append("How do you define and call a function in Python?")
        
        if "list" in lesson_content.lower():
            questions.append("How do you add and remove items from a list?")
        
        if "error" in lesson_content.lower():
            questions.append("What is the purpose of try-except blocks?")
        
        return questions[:3]  # Return max 3 questions
