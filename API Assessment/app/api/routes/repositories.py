from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.deps import get_db
from app.models.repository import Repository
from app.schemas.repository import RepositoryCreate, RepositoryResponse
from app.services.github_service import GitHubService, GitHubRepoNotFound

router = APIRouter(prefix="/repositories", tags=["Repositories"])

@router.post(
    "",
    response_model=RepositoryResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_repository(
    payload: RepositoryCreate,
    db: Session = Depends(get_db)
):
    try:
        data = await GitHubService.fetch_repository(
            payload.owner,
            payload.repo_name
        )
    except GitHubRepoNotFound:
        raise HTTPException(status_code=404, detail="Repository not found on GitHub")

    repo = Repository(**data)
    db.add(repo)
    db.commit()
    db.refresh(repo)

    return repo

@router.get(
    "/{repo_id}",
    response_model=RepositoryResponse
)
def get_repository(repo_id: int, db: Session = Depends(get_db)):
    repo = db.get(Repository, repo_id)

    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")

    return repo

@router.put(
    "/{repo_id}",
    response_model=RepositoryResponse
)
async def update_repository(repo_id: int, db: Session = Depends(get_db)):
    repo = db.get(Repository, repo_id)

    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")

    try:
        data = await GitHubService.fetch_repository(
            repo.owner,
            repo.repo_name
        )
    except GitHubRepoNotFound:
        raise HTTPException(status_code=404, detail="Repository not found on GitHub")

    for key, value in data.items():
        setattr(repo, key, value)

    db.commit()
    db.refresh(repo)

    return repo

@router.delete(
    "/{repo_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_repository(repo_id: int, db: Session = Depends(get_db)):
    repo = db.get(Repository, repo_id)

    if not repo:
        raise HTTPException(status_code=404, detail="Repository not found")

    db.delete(repo)
    db.commit()

    return None
