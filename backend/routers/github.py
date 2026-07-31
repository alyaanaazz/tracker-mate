from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from database.db import get_db
from services.github_service import check_github_activity
from services.memory_service import add_xp

router = APIRouter(prefix="/api/github", tags=["GitHub Integration"])

@router.get("/check")
async def check_commits(
    session_id: str,
    username: str = Query("alyaanaazz"),
    repo: str = Query(None),
    db: Session = Depends(get_db)
):
    activity = await check_github_activity(username=username, repo_name=repo)
    
    # Reward XP for checking / committing
    xp_gained = 0
    if activity.get("has_committed_today"):
        xp_gained = 15
        add_xp(db, session_id, xp_gained)

    return {
        "status": "success",
        "activity": activity,
        "xp_gained": xp_gained
    }
