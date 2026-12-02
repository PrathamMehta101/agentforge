
from fastapi import FastAPI

app = FastAPI(
    title="AgentForge",
    description="An autonomous AI business operations platform",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {
        "application": "AgentForge",
        "message": "AI operations platform is running"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "AgentForge API"
    }
