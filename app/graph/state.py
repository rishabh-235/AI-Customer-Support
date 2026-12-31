from typing import Any, TypedDict

class CustomerSupportState(TypedDict):
    customer_message: str
    intent: str
    selected_agent: str
    agent_result: dict[str, Any]
    final_response: str
