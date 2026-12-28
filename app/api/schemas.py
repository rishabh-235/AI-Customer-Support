# Why separate schemas from route files?
# Because API validation and business logic are different responsibilities.
# As our API grows, we may have schemas for refunds, order tracking, complaints and customer information.
# Keeping them centralized makes the code easier to maintain.

from typing import Literal
from pydantic import BaseModel, Field

class CustomerMessage(BaseModel):
    message: str = Field(
        min_length = 1,
        max_length = 4000,
        description = "Customer's message"
    )

class AssistantResponse(BaseModel):
    answer: str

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