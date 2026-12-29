import logging

from fastapi import APIRouter, HTTPException
from openrouter.errors.toomanyrequestsresponse_error import TooManyRequestsResponseError
from langchain_core.messages import SystemMessage, HumanMessage

from app.api.schemas import CustomerMessage, AssistantResponse
from app.config.llm import llm
from app.agents.intent_classifier import classify_cutomer_intent
from app.agents.order_agent import handle_order_query

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix = "/chat",
    tags = ["Chat"]
)

@router.post("", response_model = AssistantResponse)
async def chat(payload: CustomerMessage):
    message = [
        SystemMessage(
            content = (
                "You are a professional customer support assistant. "
                "Answer customer questions clearly and politely. "
                "Do not claim to access orders, process refunds, "
                "or perform business operations."
            )
        ),
        HumanMessage(
            content = payload.message
        )
    ]

    try:
        response = await llm.ainvoke(message)

        return AssistantResponse(
            answer = str(response.content)
        )
    except TooManyRequestsResponseError as exc:
        error_data = getattr(getattr(exc, "data", None), "error", None)
        metadata = getattr(error_data, "metadata", None)
        if not isinstance(metadata, dict):
            metadata = {}

        logger.warning(
            "OpenRouter rate limit (limit_source=%s, provider=%s, provider_code=%s)",
            metadata.get("limit_source"),
            metadata.get("provider_name"),
            metadata.get("provider_code"),
        )

        retry_after = exc.headers.get("Retry-After")
        raise HTTPException(
            status_code=429,
            detail="The LLM service is rate-limited right now. Please retry later.",
            headers={"Retry-After": retry_after} if retry_after else None,
        ) from exc
    except Exception as exc:
        logger.exception("LLM request failed")

        raise HTTPException(
            status_code = 502,
            detail = "Unable to process the request through the LLM service."
        ) from exc

@router.post("/classify")
async def classify(payload: CustomerMessage):

    try:
        result = await classify_cutomer_intent(payload.message)
        
        # We are using model_dump() because Pydantic v2 provides this method to convert a model instance into a Python dictionary that FastAPI can serialize.
        return result.model_dump()
    except Exception as exc:
        logger.exception("Intent classification failed")

        raise HTTPException(
            status_code = 502,
            detail = "Intent classification failed."
        ) from exc

@router.post("/order")
async def order_chat(payload: CustomerMessage):
    answer = await handle_order_query(payload.message)

    return AssistantResponse(answer=answer)
