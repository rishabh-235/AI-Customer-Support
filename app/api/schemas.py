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
