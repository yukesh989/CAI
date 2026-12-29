from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session, joinedload

from app.database.connection import get_db
from app.models.models import User, ChatHistory, StudentProfile, StudentSkill
from app.schemas.schemas import ChatMessageRequest
from app.middleware.auth import get_current_user
from app.services.chatbot_service import generate_chat_reply
from app.services.recommendation_service import get_enriched_recommendations
from app.config import settings

router = APIRouter(prefix="/api/chat", tags=["Chatbot"])


@router.get("/history")
def get_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    msgs = (
        db.query(ChatHistory)
        .filter_by(user_id=current_user.id)
        .order_by(ChatHistory.created_at.asc(), ChatHistory.id.asc())
        .limit(100)
        .all()
    )
    llm_configured = bool(settings.GEMINI_API_KEY or settings.OPENAI_API_KEY)
    return {
        "llm_configured": llm_configured,
        "active_provider": (
            "gemini-1.5-flash" if settings.GEMINI_API_KEY
            else ("gpt-4o-mini" if settings.OPENAI_API_KEY else "local-advisor")
        ),
        "messages": [
            {
                "id": m.id,
                "role": m.role,
                "message": m.message,
                "provider": m.provider,
                "created_at": m.created_at.isoformat() if m.created_at else None,
            }
            for m in msgs
        ],
    }


@router.post("")
async def send_chat_message(
    payload: ChatMessageRequest,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    user_msg = payload.message.strip()
    db.add(ChatHistory(user_id=current_user.id, role="user", message=user_msg, provider="user"))
    db.flush()

    profile = db.query(StudentProfile).filter_by(user_id=current_user.id).first()
    s_skills = (
        db.query(StudentSkill)
        .options(joinedload(StudentSkill.skill))
        .filter_by(user_id=current_user.id)
        .all()
    )
    top_recs = get_enriched_recommendations(db, current_user.id)

    user_context = {
        "name": current_user.full_name,
        "degree": profile.degree if profile else None,
        "department": profile.department if profile else None,
        "skills": [ss.skill.name for ss in s_skills if ss.skill],
        "top_careers": top_recs[:5],
    }

    reply, provider = await generate_chat_reply(user_msg, user_context)
    bot_entry = ChatHistory(
        user_id=current_user.id,
        role="assistant",
        message=reply,
        provider=provider,
    )
    db.add(bot_entry)
    db.commit()
    db.refresh(bot_entry)

    return {
        "id": bot_entry.id,
        "role": "assistant",
        "message": reply,
        "provider": provider,
        "llm_configured": provider != "local-advisor",
        "created_at": bot_entry.created_at.isoformat() if bot_entry.created_at else None,
    }


@router.delete("/history")
def clear_history(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db),
):
    db.query(ChatHistory).filter_by(user_id=current_user.id).delete()
    db.commit()
    return {"message": "Chat history cleared"}
