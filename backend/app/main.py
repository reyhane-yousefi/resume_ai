from fastapi import FastAPI, Depends

from app.auth.router import router as auth_router
from app.auth.dependencies import get_current_user
from app.resumes.router import router as resume_router


app = FastAPI(
    title="Resume AI API",
    version="1.0.0",
)


app.include_router(auth_router)
app.include_router(resume_router)


@app.get("/")
def root():
    return {
        "message": "Resume AI Backend Running 🚀"
    }


@app.get("/me")
def me(
    current_user=Depends(get_current_user),
):
    return current_user