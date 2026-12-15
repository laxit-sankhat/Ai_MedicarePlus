
from fastapi import FastAPI

app = FastAPI(
    title="Ai MedicarePlus API",
    description="AI-powered healthcare assistance platform",
    version="1.0.0",
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Ai MedicarePlus API",
        "status": "running",
    }


@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "application": "Ai MedicarePlus",
        "version": "1.0.0",
    }
