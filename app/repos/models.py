from sqlalchemy import Column, String, Integer, ForeignKey
from app.core.database import Base

class TrackedRepo(Base):
    __tablename__= 'trackedrepo'
    id = Column(Integer, primary_key=True, index=True)
    owner = Column(String)
    repo_name = Column(String)
    stars = Column(Integer)
    open_issues_count = Column(Integer)
    description = Column(String, nullable=True)
    html_url = Column(String)

class RepoIssue(Base):
    __tablename__='repo_issue'
    id = Column(Integer, primary_key= True)
    repo_id = Column(Integer, ForeignKey('trackedrepo.id'), nullable=False)
    github_issue_id = Column(Integer, unique=True)
    title = Column(String)
    state = Column(String)
    html_url = Column(String)