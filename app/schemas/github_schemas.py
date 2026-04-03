from pydantic import BaseModel
from typing import Optional, Dict, Any

class IssueCreate(BaseModel):
    title: str
    body: Optional[str] = None

class IssueResponse(BaseModel):
    id: int
    number: int
    title: str
    state: str
    html_url: str

class RepoResponse(BaseModel):
    id: int
    name: str
    full_name: str
    html_url: str
    description: Optional[str] = None

# --- NEW SCHEMAS BELOW ---

class PullRequestCreate(BaseModel):
    title: str
    head: str  # The branch containing your changes (e.g., 'feature-branch')
    base: str  # The branch you want to merge into (e.g., 'main')
    body: Optional[str] = None

class PullRequestResponse(BaseModel):
    id: int
    number: int
    title: str
    state: str
    html_url: str

class CommitDetail(BaseModel):
    message: str

class CommitResponse(BaseModel):
    sha: str
    html_url: str
    commit: CommitDetail