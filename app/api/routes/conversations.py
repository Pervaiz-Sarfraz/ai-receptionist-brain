from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.database import get_db
from app.models.conversation import Conversation
from app.schemas.conversation import (
    ConversationRequest,
    IntentResponse
)

from app.services.intent_service import extract_customer_intent


router = APIRouter()


@router.post(
    "/extract-intent",
    response_model=IntentResponse
)
async def extract_intent(
    request: ConversationRequest,
    db: AsyncSession = Depends(get_db),
):
    try:
        result = await extract_customer_intent(
            request.message
        )
    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to process customer intent"
        )

    try:
        db.add(
            Conversation(
                user_message=request.message,
                intent_result=result.model_dump(mode="json"),
            )
        )
        await db.commit()
    except SQLAlchemyError:
        await db.rollback()
        raise HTTPException(
            status_code=503,
            detail="Unable to save conversation"
        )

    return result
