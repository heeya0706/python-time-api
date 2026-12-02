from datetime import datetime
from zoneinfo import ZoneInfo
import os
import socket

from fastapi import FastAPI

app = FastAPI(
    title="Python Time API",
    description="Kubernetes deployment practice API",
    version="1.0.2"
)


@app.get("/")
def root():
    return {
        "application": "python-time-api",
        "version": "1.0.2",
        "message": "Python Time API is running - ArgoCD version"
    }


@app.get("/api/time")
def get_time():
    now = datetime.now(ZoneInfo("Asia/Seoul"))

    return {
        "application": "python-time-api",
        "version": "1.0.2",
        "datetime": now.isoformat(),
        "timezone": "Asia/Seoul",
        "hostname": socket.gethostname(),
        "pod_name": os.getenv("HOSTNAME", socket.gethostname())
    }


@app.get("/healthz")
def health():
    return {"status": "ok"}


@app.get("/readyz")
def readiness():
    return {"status": "ready"}
