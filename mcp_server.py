from mcp.server.mcpserver import MCPServer
from app.core.database import SessionLocal
from app.repos.models import TrackedRepo, RepoIssue

mcp = MCPServer('RepoPulse_AI')

@mcp.tool()
def get_tracked_repos():
    """Return all the Tracked Repos"""
    db = SessionLocal()

    try:
        repos = db.query(TrackedRepo).all()

        if not repos:
            return 'No Repo Found'
        
        return ([{'id':r.id, 'repo_name': r.repo_name, 'owner': r.owner, 'stars': r.stars} for r in repos])
    finally:
        db.close()

@mcp.tool()
def get_issues(repo_id:int):
    '''Search Repo in Repo Issue and return repo name, title and state'''
    db = SessionLocal()
    try:
        issues = db.query(RepoIssue).filter(RepoIssue.repo_id==repo_id).all()

        if not issues:
            return 'No issue found'
        
        return str([{'title': i.title, 'state': i.state} for i in issues])
    finally:
        db.close()


if __name__=='__main__':
    mcp.run()