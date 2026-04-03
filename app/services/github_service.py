import httpx
from fastapi import HTTPException, status
from app.core.config import settings

class GitHubService:
    def __init__(self):
        self.base_url = settings.GITHUB_API_BASE_URL
        self.headers = {
            "Authorization": f"Bearer {settings.GITHUB_PAT}",
            "Accept": "application/vnd.github.v3+json",
            "X-GitHub-Api-Version": "2022-11-28"
        }

    async def _make_request(self, method: str, endpoint: str, json_data: dict = None, params: dict = None):
        """Generic method to handle external HTTP calls and error handling."""
        async with httpx.AsyncClient() as client:
            try:
                response = await client.request(
                    method,
                    f"{self.base_url}{endpoint}",
                    headers=self.headers,
                    json=json_data,
                    params=params
                )
                response.raise_for_status()
                return response.json()
            except httpx.HTTPStatusError as exc:
                raise HTTPException(
                    status_code=exc.response.status_code,
                    detail=f"GitHub API Error: {exc.response.json().get('message', exc.response.text)}"
                )
            except httpx.RequestError as exc:
                raise HTTPException(
                    status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                    detail=f"Error connecting to GitHub API: {str(exc)}"
                )

    async def fetch_repos(self, username: str):
        return await self._make_request("GET", f"/users/{username}/repos")

    async def create_issue(self, owner: str, repo: str, title: str, body: str = None):
        data = {"title": title, "body": body}
        return await self._make_request("POST", f"/repos/{owner}/{repo}/issues", json_data=data)

    async def list_issues(self, owner: str, repo: str):
        return await self._make_request("GET", f"/repos/{owner}/{repo}/issues")

    # --- NEW SERVICE METHODS BELOW ---

    async def fetch_commits(self, owner: str, repo: str):
        return await self._make_request("GET", f"/repos/{owner}/{repo}/commits")

    async def create_pull_request(self, owner: str, repo: str, title: str, head: str, base: str, body: str = None):
        data = {
            "title": title,
            "head": head,
            "base": base,
            "body": body
        }
        return await self._make_request("POST", f"/repos/{owner}/{repo}/pulls", json_data=data)