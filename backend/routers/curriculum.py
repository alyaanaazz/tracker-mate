from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.db import get_db
from schemas.chat import TopicUpdateRequest, QuizSubmitRequest
from services.memory_service import get_user_progress, add_xp
from services.curriculum_service import BOOTCAMP_CURRICULUM, generate_quiz_for_topic

router = APIRouter(prefix="/api/curriculum", tags=["Curriculum"])

@router.get("/topics")
async def get_all_topics():
    return {"status": "success", "curriculum": BOOTCAMP_CURRICULUM}

@router.get("/progress/{session_id}")
async def get_progress(session_id: str, db: Session = Depends(get_db)):
    progress = get_user_progress(db, session_id)
    return {
        "status": "success",
        "session_id": session_id,
        "current_topic": progress.current_topic,
        "xp": progress.xp,
        "streak_days": progress.streak_days,
        "completed_topics": progress.completed_topics.split(",") if progress.completed_topics else []
    }

@router.post("/update-topic")
async def update_topic(req: TopicUpdateRequest, db: Session = Depends(get_db)):
    progress = get_user_progress(db, req.session_id)
    progress.current_topic = req.topic
    db.commit()
    db.refresh(progress)
    return {
        "status": "success",
        "message": f"Topik berhasil diubah ke {req.topic}",
        "current_topic": progress.current_topic
    }

@router.get("/quiz/{session_id}")
async def get_quiz(session_id: str, db: Session = Depends(get_db)):
    progress = get_user_progress(db, session_id)
    quiz = generate_quiz_for_topic(progress.current_topic)
    return {
        "status": "success",
        "topic": progress.current_topic,
        "quiz": quiz
    }

@router.post("/quiz/submit")
async def submit_quiz(req: QuizSubmitRequest, db: Session = Depends(get_db)):
    is_correct = req.selected_option_index == req.correct_option_index
    xp_gained = 25 if is_correct else 5
    new_xp = add_xp(db, req.session_id, xp_gained)

    return {
        "status": "success",
        "is_correct": is_correct,
        "xp_gained": xp_gained,
        "total_xp": new_xp,
        "feedback": "Luar biasa! Jawabanmu benar (+25 XP) 🎉" if is_correct else "Hampir benar! Tetap semangat belajar (+5 XP) 💪"
    }
