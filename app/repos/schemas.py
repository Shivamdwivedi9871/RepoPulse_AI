from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List

class RepoCreate(BaseModel):
    owner: str
    repo_name:str

class RepoResponse(BaseModel):
    id:int
    owner: str
    repo_name:str
    stars:int
    open_issues_count:int =Field(default=0, ge=0)
    description:Optional[str] = None
    html_url:str

    model_config = ConfigDict(from_attributes=True)

class ResponseRepoIssue(BaseModel):
    id: int
    repo_id: int
    github_issue_id: int
    title : str
    state :str
    html_url :str

    model_config = ConfigDict(from_attributes=True)

class PaginatedResponse(BaseModel):
    page : int
    per_page: int
    issues: List[ResponseRepoIssue]