from fastapi import FastAPI, APIRouter
from sqlalchemy.orm import Session
from app.core.database import Base, engine
from app.repos.models import TrackedRepo, RepoIssue
from app.repos.routes import router as github_router
from app.ai.routes import router as ai_router

app = FastAPI(title="RepoPulse_AI", version='1.0.1')
app.include_router(github_router)
app.include_router(ai_router)
Base.metadata.create_all(bind=engine)

@app.get('/health')
def health_check():
    return {'message': 'Ok'}