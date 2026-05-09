"""Main application entry point for the Curriculum Management backend.

This module sets up the FastAPI application, connects to the database, and
includes all API routers.  The project follows a clean architecture where
business logic lives in the `crud` module, data models are defined in
`models`, and request/response schemas are defined in `schemas`.

The application is intentionally lightweight – it only contains the
necessary imports and configuration so that the rest of the code can be
tested in isolation.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import engine, Base
from .routers import curriculum, user, lesson, assignment

# Create all tables (in a real project you would use Alembic migrations)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Curriculum Management API",
    description="API for managing courses, lessons, assignments, and users.",
    version="0.1.0",
)

# Allow CORS for local development – adjust origins in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(curriculum.router, prefix="/curriculums", tags=["Curriculums"])
app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(lesson.router, prefix="/lessons", tags=["Lessons"])
app.include_router(assignment.router, prefix="/assignments", tags=["Assignments"])

# Simple health‑check endpoint
@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "ok"}
