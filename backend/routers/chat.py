from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from schemas.chat import ChatRequest, ChatResponse
from services.memory_service import (
    get_or_create_session,
    save_message,
    get_recent_messages,
    get_user_progress,
    add_xp
)
from services.gemini_service import generate_mentor_response

router = APIRouter(prefix="/api/chat", tags=["Chat"])


@router.post("", response_model=ChatResponse)
async def chat_with_mentor(req: ChatRequest, db: Session = Depends(get_db)):
    if not req.message.strip():
        raise HTTPException(status_code=400, detail="Pesan tidak boleh kosong.")

    # 1. Get or create user session
    session = get_or_create_session(db, req.session_id, req.username, req.github_username)
    progress = get_user_progress(db, req.session_id)

    # 2. Get recent conversation history
    history = get_recent_messages(db, req.session_id, limit=10)

    # 3. Save user message to DB
    save_message(db, req.session_id, "user", req.message)

    # 4. Generate mentor response via Gemini
    mentor_reply = generate_mentor_response(
        user_message=req.message,
        history=history,
        current_topic=progress.current_topic,
        xp=progress.xp,
        streak=progress.streak_days,
        username=req.username
    )

    # 5. Save mentor response to DB
    save_message(db, req.session_id, "assistant", mentor_reply)

    # 6. Reward 5 XP for asking questions/interacting
    updated_xp = add_xp(db, req.session_id, 5)

    return ChatResponse(
        reply=mentor_reply,
        session_id=req.session_id,
        xp=updated_xp,
        streak=progress.streak_days,
        current_topic=progress.current_topic
    )
