from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from app.agents.schemas import SupervisorDecision
from app.config.llm import llm

supervisor_llm = llm.with_structured_output(
    SupervisorDecision,
    method="function_calling"
)

async def handle_customer_query(customer_message: str) -> SupervisorDecision:
    message = [
        SystemMessage(
            content = """
                You are a customer support supervisor.
                Route order tracking requests to order_agent.
                Route product and policy questions to knowledge_agent.
                Route refund requests to refund_agent.
                Route complaints to complaint_agent.
                For greetings and unrelated requests, select end.
                Never perform business operations yourself.
            """
        ),
        HumanMessage(content=customer_message)
    ]

    result = await supervisor_llm.ainvoke(message)

    return result
