from pydantic import BaseModel
from typing import Literal


class AgentOutput(BaseModel):
    agent: str

    decision: str
    # Example: "continue_learning", "apply_now", etc.

    confidence: float
    # Value between 0 and 1

    reasoning: str
    # Why agent made this decision

    urgency: Literal["low", "medium", "high"]
    # Priority level