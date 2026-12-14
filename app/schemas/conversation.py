from pydantic import BaseModel, Field
from typing import Literal


class ConversationRequest(BaseModel):
    message: str = Field(
        min_length=5,
        description="Customer's conversation message"
    )


class IntentResponse(BaseModel):
    customer_name: str | None = None
    service: str | None = None
    preferred_date: str | None = None
    preferred_time: str | None = None
    address: str | None = None

    intent: Literal[
        "book_appointment",
        "ask_question",
        "cancel_appointment",
        "reschedule_appointment",
        "other"
    ]

    missing_information: list[str] = Field(
        default_factory=list
    )