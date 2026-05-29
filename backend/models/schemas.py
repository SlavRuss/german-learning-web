from pydantic import BaseModel, EmailStr, Field, field_validator
from datetime import datetime
from typing import Optional, List, Any
import re

class UserRegister(BaseModel):
    username: str = Field(..., min_length=2, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class UserResponse(BaseModel):
    id: int
    username: str
    email: str
    current_level: str
    current_day: int
    completed_tasks: int
    daily_words_enabled: bool
    notifications_enabled: bool
    reminder_time: str
    created_at: datetime
    
    class Config:
        from_attributes = True

class SettingsUpdate(BaseModel):
    username: Optional[str] = Field(None, min_length=2, max_length=50)
    current_level: Optional[str] = None
    daily_words_enabled: Optional[bool] = None
    notifications_enabled: Optional[bool] = None
    reminder_time: Optional[str] = None
    
    @field_validator('current_level')
    def validate_level(cls, v):
        if v and v not in ['A1', 'A2', 'B1', 'B2']:
            raise ValueError('Level must be A1, A2, B1, or B2')
        return v
    
    @field_validator('reminder_time')
    def validate_time(cls, v):
        if v:
            pattern = r'^([0-1][0-9]|2[0-3]):[0-5][0-9]$'
            if not re.match(pattern, v):
                raise ValueError('Time must be in HH:MM format')
        return v

class Task(BaseModel):
    id: int
    type: str
    question: str
    options: Optional[List[str]] = None
    correct_answer: Optional[int] = None
    word: Optional[str] = None
    explanation: Optional[str] = None
    pairs: Optional[List[dict]] = None
    words: Optional[List[str]] = None
    translation: Optional[str] = None
    correct_order: Optional[List[int]] = None
    audio_text: Optional[str] = None
    sentence: Optional[str] = None

class Lesson(BaseModel):
    day: int
    level: str
    title: str
    tasks: List[Task]

class AnswerCheck(BaseModel):
    task_id: int
    answer: Any

class AnswerResponse(BaseModel):
    is_correct: bool
    explanation: str
    correct_answer: Optional[str] = None

class ProgressResponse(BaseModel):
    level: str
    day: int
    completed_tasks: int
    total_tasks: int
    is_completed: bool

class WordResponse(BaseModel):
    german: str
    transcription: str
    translation: str
    example: str
    level: str
    learned_today_count: int

class WordHistoryResponse(BaseModel):
    word_date: str
    word_data: dict