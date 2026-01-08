import httpx
from datetime import datetime


class GitHubRepoNotFound(Exception):
    pass


class GitHubService:
    BASE_URL = "https://api.github.com"

    @staticmethod
    async def fetch_repository(owner: str, repo_name: str) -> dict:
        url = f"{GitHubService.BASE_URL}/repos/{owner}/{repo_name}"

        async with httpx.AsyncClient(timeout=10.0) as client:
            response = await client.get(url)

        if response.status_code == 404:
            raise GitHubRepoNotFound("Repository not found on GitHub")

        response.raise_for_status()

        data = response.json()

        return {
            "owner": owner,
            "repo_name": repo_name,
            "stars": data["stargazers_count"],
            "forks": data["forks_count"],
            "open_issues": data["open_issues_count"],
            "last_fetched": datetime.utcnow(),
        }
