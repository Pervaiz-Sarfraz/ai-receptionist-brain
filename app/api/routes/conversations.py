from fastapi import APIRouter, HTTPException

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
    request: ConversationRequest
):
    try:
        result = await extract_customer_intent(
            request.message
        )

        return result

    except Exception:
        raise HTTPException(
            status_code=502,
            detail="Unable to process customer intent"
        )