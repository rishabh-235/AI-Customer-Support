import logging

from fastapi import APIRouter, HTTPException
from openrouter.errors.toomanyrequestsresponse_error import TooManyRequestsResponseError
from langchain_core.messages import SystemMessage, HumanMessage

from app.api.schemas import CustomerMessage, AssistantResponse
from app.config.llm import llm
from app.agents.intent_classifier import classify_cutomer_intent
from app.agents.order_agent import handle_order_query
from app.graph.workflow import workflow

logger = logging.getLogger(__name__)

router = APIRouter(
    prefix = "/chat",
    tags = ["Chat"]
)

@router.post("", response_model = AssistantResponse)
async def chat(payload: CustomerMessage):
    
    workflow_result = await workflow.ainvoke(
        {
            "customer_message": payload.message,
            "intent": "",
            "selected_agent": "",
            "agent_result": {},
            "final_response": ""
        }
    )

    return AssistantResponse(answer = workflow_result["final_response"])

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

@router.post("/order", response_model = AssistantResponse)
async def order_chat(payload: CustomerMessage):
    agent_result = await handle_order_query(payload.message)
    answer = agent_result.message

    return AssistantResponse(answer=answer)
