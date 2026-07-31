from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime

class ChatRequest(BaseModel):
    session_id: str
    message: str
    username: Optional[str] = "Tech Student"
    github_username: Optional[str] = "alyaanaazz"

class MessageSchema(BaseModel):
    role: str
    content: str
    timestamp: Optional[datetime] = None

    class Config:
        from_attributes = True

class ChatResponse(BaseModel):
    reply: str
    session_id: str
    xp: int
    streak: int
    current_topic: str

class TopicUpdateRequest(BaseModel):
    session_id: str
    topic: str

class QuizSubmitRequest(BaseModel):
    session_id: str
    selected_option_index: int
    correct_option_index: int

class GitHubCheckRequest(BaseModel):
    session_id: str
    github_username: Optional[str] = "alyaanaazz"
    repo_name: Optional[str] = None
