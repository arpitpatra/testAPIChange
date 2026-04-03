from fastapi import FastAPI
from app.api.endpoints import router as github_router
from app.core.config import settings

app = FastAPI(
    title=settings.PROJECT_NAME,
    description="A simple cloud connector to GitHub built with FastAPI.",
    version="1.0.0"
)

# Register the API endpoints
app.include_router(github_router, prefix="/api/v1", tags=["GitHub Connector"])

@app.get("/", tags=["Health"])
async def root():
    return {"message": f"Welcome to {settings.PROJECT_NAME}. Visit /docs for the interactive Swagger UI."}