from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.routers import auth, posts, comments
from app.db import base  # import to register models
from app.db.session import engine
from sqlalchemy import text

app = FastAPI(title=settings.PROJECT_NAME)

# CORS middleware for cross-origin requests (useful during development)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve static files (uploaded images)
app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(auth.router)
app.include_router(posts.router)
app.include_router(comments.router)

@app.on_event("startup")
def on_startup():
    # Create database tables if they don't exist (simple convenience for local dev).
    # For production use Alembic migrations instead.
    from app.db.base import Base
    Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"message": "Welcome to FastAPI Blog (Pydantic v2)"}
