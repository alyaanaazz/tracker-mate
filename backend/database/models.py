from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Date
from sqlalchemy.orm import relationship
from datetime import datetime, date
from database.db import Base

class UserSession(Base):
    __tablename__ = "sessions"

    session_id = Column(String, primary_key=True, index=True)
    username = Column(String, default="Tech Student")
    github_username = Column(String, default="alyaanaazz")
    created_at = Column(DateTime, default=datetime.utcnow)

    messages = relationship("Message", back_populates="session", cascade="all, delete-orphan")
    progress = relationship("UserProgress", back_populates="session", uselist=False, cascade="all, delete-orphan")

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    session_id = Column(String, ForeignKey("sessions.session_id"))
    role = Column(String)  # 'user' or 'assistant'
    content = Column(Text)
    timestamp = Column(DateTime, default=datetime.utcnow)

    session = relationship("UserSession", back_populates="messages")

class UserProgress(Base):
    __tablename__ = "user_progress"

    session_id = Column(String, ForeignKey("sessions.session_id"), primary_key=True)
    current_topic = Column(String, default="Python Basics & OOP")
    xp = Column(Integer, default=50)
    streak_days = Column(Integer, default=1)
    last_activity_date = Column(Date, default=date.today)
    completed_topics = Column(Text, default="HTML,CSS,Git Basics")

    session = relationship("UserSession", back_populates="progress")
