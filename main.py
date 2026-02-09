from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime

from hasher import compute_hash
from ai_sentinel import analyze_media
from registry import store_verification, get_verification, REGISTRY

app = FastAPI(title="TruthStamp Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/verify/media")
async def verify_media(file: UploadFile = File(...)):
    file_bytes = await file.read()

    fingerprint = compute_hash(file_bytes)

    confidence, is_real = analyze_media(
        file_bytes=file_bytes,
        media_type=file.content_type
    )

    store_verification(
        fingerprint=fingerprint,
        confidence=confidence,
        status="VERIFIED_REAL" if is_real else "FLAGGED_FAKE"
    )

    return {
        "hash": fingerprint,
        "confidence": confidence,
        "status": "VERIFIED_REAL" if is_real else "FLAGGED_FAKE",
        "network": "Polygon Public Registry (Simulated)"
    }

@app.get("/verify/{hash}")
def verify_hash(hash: str):
    record = get_verification(hash)

    if not record:
        raise HTTPException(status_code=404, detail="Not verified")

    return record

@app.post("/verify/certificate")
async def submit_certificate(
    file: UploadFile = File(...),
    claimant: str = "student"
):
    file_bytes = await file.read()
    fingerprint = compute_hash(file_bytes)

    REGISTRY[fingerprint] = {
        "hash": fingerprint,
        "status": "PENDING_APPROVAL",
        "claimant": claimant,
        "timestamp": datetime.utcnow().isoformat(),
        "network": "Pending"
    }

    return {
        "hash": fingerprint,
        "status": "PENDING_APPROVAL"
    }


@app.post("/admin/approve/{hash}")
def approve_certificate(hash: str):
    record = REGISTRY.get(hash)

    if not record:
        raise HTTPException(status_code=404, detail="Not found")

    record["status"] = "VERIFIED_REAL"
    record["network"] = "Polygon Public Registry"

    return record
