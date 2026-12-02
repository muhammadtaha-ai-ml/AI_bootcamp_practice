from fastapi import FastAPI

from app.routes import user_routes


app = FastAPI(
    title="User Management API",
    description="My FastAPI project with folder structure",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "This is my first API"
    }


app.include_router(user_routes.router)