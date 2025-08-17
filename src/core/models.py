from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
import uuid

class ChatMessage(BaseModel):
    """Model for chat messages"""
    role: str = Field(..., description="Role of the message sender (user/assistant)")
    content: str = Field(..., description="Content of the message")
    timestamp: datetime = Field(default_factory=datetime.now)
    
class ChatRequest(BaseModel):
    """Model for chat requests"""
    message: str = Field(..., description="User message")
    conversation_id: Optional[str] = Field(None, description="Conversation ID for context")
    user_id: Optional[str] = Field(None, description="User ID")
    
class ChatResponse(BaseModel):
    """Model for chat responses"""
    response: str = Field(..., description="Assistant response")
    conversation_id: str = Field(..., description="Conversation ID")
    message_id: str = Field(default_factory=lambda: str(uuid.uuid4()), description="Unique message ID")
    timestamp: datetime = Field(default_factory=datetime.now)
    
class Conversation(BaseModel):
    """Model for conversation history"""
    conversation_id: str = Field(..., description="Unique conversation ID")
    user_id: Optional[str] = Field(None, description="User ID")
    messages: List[ChatMessage] = Field(default_factory=list)
    created_at: datetime = Field(default_factory=datetime.now)
    updated_at: datetime = Field(default_factory=datetime.now)
    
class LangGraphState(BaseModel):
    """State model for LangGraph workflow"""
    messages: List[ChatMessage] = Field(default_factory=list)
    current_message: Optional[str] = Field(None, description="Current message being processed")
    response: Optional[str] = Field(None, description="Generated response")
    metadata: Dict[str, Any] = Field(default_factory=dict)

# Simple models for adaptive learning

class Lesson(BaseModel):
    """Simple lesson model"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str = Field(..., description="Title of the lesson")
    content: str = Field(..., description="Lesson content")
    difficulty: str = Field(..., description="Difficulty: easy, medium, hard")
    duration: int = Field(..., description="Duration in minutes")
    order: int = Field(..., description="Order in learning path")

class Assessment(BaseModel):
    """Simple assessment model"""
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    lesson_id: str = Field(..., description="Lesson this test is for")
    questions: List[str] = Field(..., description="Test questions")
    answers: List[str] = Field(..., description="Correct answers")
    passing_score: int = Field(..., description="Minimum score to pass (0-100)")

class TestResult(BaseModel):
    """Simple test result model"""
    user_id: str = Field(..., description="User who took the test")
    assessment_id: str = Field(..., description="Test taken")
    score: int = Field(..., description="Score achieved (0-100)")
    passed: bool = Field(..., description="Did they pass?")
    completed_at: datetime = Field(default_factory=datetime.now)

class LearningPath(BaseModel):
    """Simple learning path model"""
    subject: str = Field(..., description="Subject to learn (e.g., Python)")
    lessons: List[Lesson] = Field(default_factory=list, description="Lessons in order")
    assessments: List[Assessment] = Field(default_factory=list, description="Tests for lessons")

class UserProgress(BaseModel):
    """Simple user progress tracking"""
    user_id: str = Field(..., description="User ID")
    subject: str = Field(..., description="Subject being learned")
    current_lesson: int = Field(default=0, description="Current lesson index")
    completed_lessons: List[str] = Field(default_factory=list, description="Completed lesson IDs")
    test_scores: List[int] = Field(default_factory=list, description="Test scores")
    current_difficulty: str = Field(default="easy", description="Current difficulty level")
