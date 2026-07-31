from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from database.models import UserSession, Message, UserProgress
from datetime import datetime, date

def get_or_create_session(db: Session, session_id: str, username: str = "Tech Student", github_username: str = "alyaanaazz"):
    session = db.query(UserSession).filter(UserSession.session_id == session_id).first()
    
    if not session:
        try:
            # 1. Create the session
            session = UserSession(session_id=session_id, username=username, github_username=github_username)
            db.add(session)
            db.flush() # Flush pushes to DB to get IDs/check constraints without committing yet
            
            # 2. Initialize user progress in the same transaction
            progress = UserProgress(session_id=session_id)
            db.add(progress)
            
            # 3. Commit both together
            db.commit()
            db.refresh(session)
        except IntegrityError:
            # 4. If another concurrent request already created it, rollback and fetch theirs
            db.rollback()
            session = db.query(UserSession).filter(UserSession.session_id == session_id).first()
    else:
        # Update streak logic
        progress = db.query(UserProgress).filter(UserProgress.session_id == session_id).first()
        if progress:
            today = date.today()
            if progress.last_activity_date:
                days_diff = (today - progress.last_activity_date).days
                if days_diff == 1:
                    progress.streak_days += 1
                elif days_diff > 1:
                    progress.streak_days = 1
            progress.last_activity_date = today
            db.commit()
            
    return session

def save_message(db: Session, session_id: str, role: str, content: str):
    msg = Message(session_id=session_id, role=role, content=content, timestamp=datetime.utcnow())
    db.add(msg)
    db.commit()
    db.refresh(msg)
    return msg

def get_recent_messages(db: Session, session_id: str, limit: int = 10):
    messages = (
        db.query(Message)
        .filter(Message.session_id == session_id)
        .order_by(Message.id.desc())
        .limit(limit)
        .all()
    )
    return list(reversed(messages))

def get_user_progress(db: Session, session_id: str):
    progress = db.query(UserProgress).filter(UserProgress.session_id == session_id).first()
    
    if not progress:
        try:
            progress = UserProgress(session_id=session_id)
            db.add(progress)
            db.commit()
            db.refresh(progress)
        except IntegrityError:
            db.rollback()
            progress = db.query(UserProgress).filter(UserProgress.session_id == session_id).first()
            
    return progress

def add_xp(db: Session, session_id: str, points: int):
    progress = get_user_progress(db, session_id)
    progress.xp += points
    db.commit()
    db.refresh(progress)
    return progress.xp