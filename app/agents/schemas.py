from typing import Any, Literal
from pydantic import BaseModel, Field

# agent: Identifies which agent produced the response.
# status: Indicates whether the operation succeeded, failed, or needs human intervention.
# data: Contains structured information.
# message: Contains a human-readable summary.
class AgentResult(BaseModel):

    agent: str
    status: Literal["success", "error", "needs_human"]
    data: dict[str, Any] = Field(default_factory = dict)
    message: str

class SupervisorDecision(BaseModel):
    intent: Literal[
        "order_tracking",
        "product_question",
        "refund_request",
        "complaint",
        "other"
    ] = Field(description="Primary intent of the customer")

    selected_agent: Literal[
        "order_agent",
        "knowledge_agent",
        "refund_agent",
        "complaint_agent",
        "end"
    ] = Field(description="Agent responsible for the request")

class CustomerIntent(BaseModel):
    
    intent: Literal[
        "order_tracking",
        "refund_request",
        "product_question",
        "complaint",
        "other"
    ] = Field(
        description = "The primary intent of the customer"
    )

    order_id: str | None = Field(
        description = "Order ID if explicitly provided, otherwise null"
    )

    requires_tool: bool = Field(
        description = "Whether an external business operation or lookup is required"
    )

    priority: Literal[
        "low",
        "medium",
        "high"
    ] = Field(
        description = "Priority of the customer's request"
    )