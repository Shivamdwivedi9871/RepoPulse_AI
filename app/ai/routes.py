from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.repos.models import TrackedRepo, RepoIssue
from app.ai.rag import sync_issues, ask_question
from app.ai.agents import run_agent

router = APIRouter(prefix='/ai', tags=['AI Assistance'])

class AskQuestion(BaseModel):
    question:str

@router.post('/sync', status_code=200)
def sync(db:Session=Depends(get_db)):
    count = sync_issues(db)
    
    return {'message':f'Synced {count} isuues'}

@router.post('/ask', status_code=200)
def ask_questions(question:AskQuestion, db:Session=Depends(get_db)):
    answer = ask_question(question.question)

    return {'answer': answer}

@router.post('/run-agent', status_code=200)
def agent_execute(question:AskQuestion, db:Session=Depends(get_db)):
    answer = run_agent(question.question, db)
    return {'answer': answer}