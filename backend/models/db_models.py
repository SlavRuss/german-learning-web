from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON, ForeignKey, Index
from sqlalchemy.orm import relationship
from datetime import datetime
from backend.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100), nullable=False)
    email = Column(String(100), unique=True, nullable=False, index=True)
    hashed_password = Column(String(200), nullable=False)
    
    current_level = Column(String(10), default="A1")
    current_day = Column(Integer, default=1)
    completed_tasks = Column(Integer, default=0)
    
    daily_words_enabled = Column(Boolean, default=True)
    notifications_enabled = Column(Boolean, default=True)
    reminder_time = Column(String(5), default="19:00")
    
    created_at = Column(DateTime, default=datetime.now)
    updated_at = Column(DateTime, default=datetime.now, onupdate=datetime.now)
    
    word_history = relationship("UserWordHistory", back_populates="user", cascade="all, delete-orphan")
    progress = relationship("UserProgress", back_populates="user", cascade="all, delete-orphan")

class UserWordHistory(Base):
    __tablename__ = "user_word_history"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    word_date = Column(String(10), nullable=False)
    word_index = Column(Integer, nullable=False)
    word_data = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    
    user = relationship("User", back_populates="word_history")
    
    __table_args__ = (
        Index('ix_user_word_history_user_date', 'user_id', 'word_date'),
    )

class UserProgress(Base):
    __tablename__ = "user_progress"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    level = Column(String(10), nullable=False)
    day = Column(Integer, nullable=False)
    completed_tasks = Column(Integer, default=0)
    is_completed = Column(Boolean, default=False)
    completed_at = Column(DateTime, nullable=True)
    
    user = relationship("User", back_populates="progress")
    
    __table_args__ = (
        Index('ix_user_progress_user_level_day', 'user_id', 'level', 'day', unique=True),
    )