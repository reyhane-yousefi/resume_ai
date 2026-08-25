from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.db.database import engine
from app.db.base import Base
import app.models

from app.auth.router import router as auth_router
from app.jobs.router import router as jobs_router
from app.resumes.router import router as resume_router
from app.dashboard.router import router as dashboard_router
from app.api.routes.analysis import router as analysis_router


app = FastAPI(
    title="Resume AI API",
    version="1.0.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:5174",
        "http://127.0.0.1:5174",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Base.metadata.create_all(bind=engine)


app.include_router(auth_router)
app.include_router(resume_router)
app.include_router(jobs_router)
app.include_router(dashboard_router)
app.include_router(analysis_router)


@app.get(
    "/",
    tags=["Health"],
)
def root():
    return {
        "message": "Resume AI Backend Running 🚀",
        "status": "ok",
    }