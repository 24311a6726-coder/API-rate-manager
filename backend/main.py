
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import time
import threading

from backend.algorithms import (
    FixedWindowCounter,
    SlidingWindowCounter,
    TokenBucket
)

app = FastAPI(title="API Rate Manager")

managers = {}
manager_lock = threading.Lock()


class RequestData(BaseModel):
    client_id: str
    algorithm: str
    limit: int = 5
    window: int = 10
    capacity: int = 5
    refill_rate: float = 0.5
    timestamp: Optional[float] = None


@app.get("/")
def home():
    return {"message": "Welcome to API Rate Manager"}


@app.get("/health")
def health():
    return {"status": "running"}


@app.post("/request")
def check_request(data: RequestData):

    if data.limit <= 0 or data.window <= 0 or data.capacity <= 0:
        raise HTTPException(
            status_code=400,
            detail="Limit, window and capacity must be positive"
        )

    if data.refill_rate < 0:
        raise HTTPException(
            status_code=400,
            detail="Refill rate cannot be negative"
        )

    algorithm = data.algorithm.lower()

    key = (
        algorithm,
        data.limit,
        data.window,
        data.capacity,
        data.refill_rate
    )

    with manager_lock:
        if key not in managers:
            if algorithm == "fixed":
                managers[key] = FixedWindowCounter(
                    data.limit, data.window
                )

            elif algorithm == "sliding":
                managers[key] = SlidingWindowCounter(
                    data.limit, data.window
                )

            elif algorithm == "token":
                managers[key] = TokenBucket(
                    data.capacity, data.refill_rate
                )

            else:
                raise HTTPException(
                    status_code=400,
                    detail="Choose fixed, sliding or token"
                )

        manager = managers[key]

    timestamp = (
        data.timestamp
        if data.timestamp is not None
        else time.monotonic()
    )

    allowed = manager.allow_request(data.client_id, timestamp)

    return {
        "client_id": data.client_id,
        "algorithm": algorithm,
        "result": "ALLOW" if allowed else "BLOCK",
        "allowed": allowed,
        "timestamp": timestamp
    }
