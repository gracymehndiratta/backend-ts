from schemas import VerificationResult
from datetime import datetime

REGISTRY: dict[str, VerificationResult] = {}

def store_verification(hash: str, confidence: float, is_real: bool):
    REGISTRY[hash] = VerificationResult(
        hash=hash,
        confidence=confidence,
        status="VERIFIED_REAL" if is_real else "FLAGGED_FAKE",
        timestamp=datetime.utcnow().strftime("%b %d, %Y · %H:%M UTC"),
        network="Polygon Public Registry",
    )

def get_verification(hash: str) -> VerificationResult | None:
    return REGISTRY.get(hash)
