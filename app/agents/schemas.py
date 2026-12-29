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
