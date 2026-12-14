from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Conversation
from app.db.session import get_session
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
    session: AsyncSession = Depends(get_session),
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

    conversation = Conversation(
        message=request.message,
        customer_name=result.customer_name,
        service=result.service,
        preferred_date=result.preferred_date,
        preferred_time=result.preferred_time,
        address=result.address,
        intent=result.intent,
        missing_information=result.missing_information,
    )
    session.add(conversation)

    try:
        await session.commit()
    except SQLAlchemyError:
        await session.rollback()
        raise HTTPException(
            status_code=503,
            detail="Unable to save conversation"
        )

    return result
