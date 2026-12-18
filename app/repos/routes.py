import httpx
from fastapi import APIRouter, Depends, Query
from fastapi.exceptions import HTTPException
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.repos.models import TrackedRepo, RepoIssue
from app.repos.schemas import RepoResponse, RepoCreate, ResponseRepoIssue, PaginatedResponse
from app.core.config import settings

router = APIRouter(prefix='/repo', tags=['Track Repo'])

@router.post('/create', response_model=RepoResponse, status_code=200)
def create_repo(data:RepoCreate, db:Session=Depends(get_db)):
    repo = db.query(TrackedRepo).filter(TrackedRepo.repo_name == data.repo_name).first()
    if repo:
        raise HTTPException(status_code=400, detail='Repo Already exist')
    
    base_url = "https://"+"api.github.com/repos/"
    res = httpx.get(f'{base_url}{data.owner}/{data.repo_name}', follow_redirects=True)
    if res.status_code !=200:
        raise HTTPException(status_code=res.status_code, detail='Github repo not found')
    gh = res.json()
    create_repo = TrackedRepo(owner=data.owner, repo_name=data.repo_name, stars=gh['stargazers_count'], open_issues_count=gh['open_issues_count'], description=gh['description'], html_url=gh['html_url'])
    db.add(create_repo)
    db.commit()
    db.refresh(create_repo)

    return create_repo

@router.get('', response_model=list[RepoResponse], status_code=200)
def get_repo(db:Session=Depends(get_db)):
    repo = db.query(TrackedRepo).all()

    return repo

@router.post('/{repo_id}/sync_issues', response_model=list[ResponseRepoIssue])
def sync_issue(repo_id:int, per_page:int=Query(default=10, ge=1, le=50),db:Session=Depends(get_db)):
    repo = db.query(TrackedRepo).filter(TrackedRepo.id==repo_id).first()
    if not repo:
        raise HTTPException(status_code=404, detail='Repo not found')
    base_url = "https://" + "api.github.com/repos/"
    res = httpx.get(f'{base_url}{repo.owner}/{repo.repo_name}/issues?per_page={per_page}', follow_redirects=True)

    if res.status_code != 200:
        raise HTTPException(status_code=res.status_code, detail='No repo found')
    gh = res.json()
    
    saved = []
    for item in gh:
        if "pull_request" in item:
            continue
        if db.query(RepoIssue).filter(RepoIssue.github_issue_id==item['id']).first():
            continue
        create_repo_issue =RepoIssue(repo_id=repo.id, github_issue_id=item['id'], title=item['title'], state=item['state'], html_url=item['html_url'])
        saved.append(create_repo_issue)
        db.add(create_repo_issue)
    
    db.commit()

    for s in saved:
        db.refresh(s)
    
    if saved and settings.DISCORD_WEBHOOK_URL:
        try:
            httpx.post(settings.DISCORD_WEBHOOK_URL, json={'content': f"{len(saved)} new isuue(S) synced for {repo.owner}/{repo.repo_name}"})
        except Exception:
            pass
    return saved
