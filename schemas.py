from pydantic import BaseModel
from typing import Literal

class VerificationResult(BaseModel):
    hash: str
    confidence: float
    status: Literal["VERIFIED_REAL", "FLAGGED_FAKE"]
    timestamp: str
    network: str
