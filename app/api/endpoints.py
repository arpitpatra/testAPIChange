from fastapi import APIRouter, Depends
from typing import List
from app.services.github_service import GitHubService
from app.schemas.github_schemas import (
    RepoResponse,
    IssueResponse,
    IssueCreate,
    PullRequestCreate,
    PullRequestResponse,
    CommitResponse
)

router = APIRouter()

def get_github_service() -> GitHubService:
    return GitHubService()

@router.get("/repos/{username}", response_model=List[RepoResponse], summary="Fetch repositories for a user/org")
async def get_user_repos(username: str, service: GitHubService = Depends(get_github_service)):
    return await service.fetch_repos(username)

@router.post("/repos/{owner}/{repo}/create-issue", response_model=IssueResponse, summary="Create an issue in a repository")
async def create_new_issue(owner: str, repo: str, issue: IssueCreate, service: GitHubService = Depends(get_github_service)):
    return await service.create_issue(owner, repo, issue.title, issue.body)

@router.get("/repos/{owner}/{repo}/list-issues", response_model=List[IssueResponse], summary="List issues from a repository")
async def get_repo_issues(owner: str, repo: str, service: GitHubService = Depends(get_github_service)):
    return await service.list_issues(owner, repo)

# --- NEW ENDPOINTS BELOW ---

@router.get("/repos/{owner}/{repo}/commits", response_model=List[CommitResponse], summary="Fetch commits from a repository")
async def get_repo_commits(owner: str, repo: str, service: GitHubService = Depends(get_github_service)):
    return await service.fetch_commits(owner, repo)

@router.post("/repos/{owner}/{repo}/create-pull-request", response_model=PullRequestResponse, summary="Create a pull request (bonus)")
async def create_pull_request(owner: str, repo: str, pr: PullRequestCreate, service: GitHubService = Depends(get_github_service)):
    return await service.create_pull_request(owner, repo, pr.title, pr.head, pr.base, pr.body)