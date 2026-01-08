from pydantic import BaseModel, Field
from datetime import datetime


# 🔹 Base schema (shared fields)
class RepositoryBase(BaseModel):
    owner: str = Field(..., min_length=1, max_length=100)
    repo_name: str = Field(..., min_length=1, max_length=100)


# 🔹 Request schema (POST)
class RepositoryCreate(RepositoryBase):
    pass


# 🔹 Response schema (GET)
class RepositoryResponse(RepositoryBase):
    id: int
    stars: int
    forks: int
    open_issues: int
    last_fetched: datetime

    class Config:
        from_attributes = True
