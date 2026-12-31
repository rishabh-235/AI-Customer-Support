# This file contains the functions that performs individual workflow steps.

from app.graph.state import CustomerSupportState
from app.agents.order_agent import handle_order_query
from app.agents.supervisor import handle_customer_query



async def supervisor_node(state: CustomerSupportState) -> dict:
    decision = await handle_customer_query(state["customer_message"])

    return {
        "intent": decision.intent,
        "selected_agent": decision.selected_agent
    }

async def order_agent_node(state: CustomerSupportState) -> dict:
    result = await handle_order_query(state["customer_message"])

    return {
        "agent_result": result.model_dump()
    }

async def knowledge_agent_node(state: CustomerSupportState) -> dict:
    
    return {
        "agent_result": {
            "agent": "knowledge_agent",
            "status": "success",
            "data": {},
            "message": "Knowledge agent implementation is pending."
        }
    }

async def refund_agent_node(state: CustomerSupportState) -> dict:
    
    return {
        "agent_result": {
            "agent": "refund_agent",
            "status": "success",
            "data": {},
            "message": "Refund agent implementation is pending."
        }
    }

async def complaint_agent_node(state: CustomerSupportState) -> dict:

    return {
        "agent_result": {
            "agent": "complaint_agent",
            "status": "success",
            "data": {},
            "message": "Complaint agent implementation is pending."
        }
    }

def final_response_node(state: CustomerSupportState) -> dict:
    result = state.get("agent_result", {})

    return {
        "final_response": result.get(
            "message",
            "I could not process your request."
        )
    }
