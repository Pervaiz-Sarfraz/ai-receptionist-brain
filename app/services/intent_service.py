from groq import AsyncGroq

from app.core.config import settings
from app.schemas.conversation import IntentResponse


client = AsyncGroq(
    api_key=settings.GROQ_API_KEY
)


async def extract_customer_intent(
    message: str
) -> IntentResponse:

    response = await client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an AI receptionist assistant. Extract details "
                    "from the customer's message. Never invent information; "
                    "use null for unknown details and list them in "
                    "missing_information.\n\n"
                    "You MUST include the intent field and choose exactly one "
                    "of these values: book_appointment, ask_question, "
                    "cancel_appointment, reschedule_appointment, or other. "
                    "Use other only when no listed intent applies. Do not "
                    "omit any key in the required JSON shape.\n\n"
                    "Return valid JSON only, using this shape:\n"
                    "{\n"
                    '  "customer_name": null,\n'
                    '  "service": null,\n'
                    '  "preferred_date": null,\n'
                    '  "preferred_time": null,\n'
                    '  "address": null,\n'
                    '  "intent": "other",\n'
                    '  "missing_information": []\n'
                    "}"
                )
            },
            {
                "role": "user",
                "content": message
            }
        ],
        response_format={"type": "json_object"},
        temperature=0
    )

    result = response.choices[0].message.content

    if not result:
        raise ValueError("Groq returned an empty intent response")

    # Pydantic validates the JSON and enforces the required Literal intent.
    return IntentResponse.model_validate_json(result)
