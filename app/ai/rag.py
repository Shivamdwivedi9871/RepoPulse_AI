from google import genai
import chromadb
from sqlalchemy.orm import Session
from app.repos.models import TrackedRepo, RepoIssue
from app.core.config import settings

ai_client=genai.Client(api_key=settings.GEMINI_API_KEY)
chroma_client = chromadb.PersistentClient(path='./chroma_db')
collections = chroma_client.get_or_create_collection("repoissue")

def sync_issues(db:Session):
    repoissues = db.query(RepoIssue).all()

    if not repoissues:
        return 0
    
    for issue in repoissues:
        collections.upsert(
            ids = [str(issue.id)],
            documents=[f'{issue.repo_id}, {issue.github_issue_id}, {issue.title}, state={issue.state}, html_url = {issue.html_url}']
        )

    return len(repoissues)

def ask_question(question:str):
    results = collections.query(query_texts=[question], n_results=3)
    context = '\n'.join(results['documents'][0])
    prompt = f'Answer Only from this repo data: \n {context}\n\nQuestion:{question}'
    response = ai_client.models.generate_content(model="gemini-3.5-flash-lite", contents=prompt)

    return response.text