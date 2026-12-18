from google import genai
from google.genai import types
from sqlalchemy.orm import Session
from app.core.config import settings
from app.repos.models import TrackedRepo, RepoIssue
import httpx
from fastapi.exceptions import HTTPException

ai_clinet = genai.Client(api_key=settings.GEMINI_API_KEY)

def run_agent(question:str, db:Session):
    
    def get_repo_issue(repo_name:str)->str:
        '''Search name from repo and return repo name and issues'''
        repo = db.query(TrackedRepo).filter(TrackedRepo.repo_name.ilike(f'%{repo_name}%')).first()

        if not repo:
            return 'No Repo Found'
        
        issues = db.query(RepoIssue).filter(RepoIssue.repo_id==repo.id).all()

        if not issues:
            return ' No issue found'
        
        return str({'repo': repo.repo_name, 'stars':repo.stars, 'issues': [{'title':i.title, 'state':i.state} for i in issues]})

    
    def send_dicord_alert(message:str)-> str:
        '''Send a alert Message for Repo issue to Discord channels'''
        if not settings.DISCORD_WEBHOOK_URL:
            return f'Incorrect or wrong DISCORD URL'
        
        send = httpx.post(settings.DISCORD_WEBHOOK_URL, json={'content': f'{message}'})

        return 'Alert sent to Discord'
    
    response = ai_clinet.models.generate_content(
        model="gemini-3.5-flash-lite", 
        contents=question, 
        config=types.GenerateContentConfig(tools=[get_repo_issue, send_dicord_alert])
        )
    return response.text