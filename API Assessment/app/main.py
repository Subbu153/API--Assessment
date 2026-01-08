from fastapi import FastAPI

from app.core.database import engine, Base
from app.models.repository import Repository

# Create tables (temporary for development)
#Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="GitHub Repository Insights Manager",
    version="1.0.0"
)

from app.api.routes.repositories import router as repo_router

app.include_router(repo_router)

@app.get("/", tags=["Root"])
def root():
    return {"message": "GitHub Repository Insights API is running"}

@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok"}
