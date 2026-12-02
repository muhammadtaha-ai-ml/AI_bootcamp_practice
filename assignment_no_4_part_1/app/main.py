from fastapi import FastAPI
from app.routes import student_routes

app = FastAPI(
    title="Student Course Registration API"
)


@app.get("/")
def home():
    return {
        "message": "Student Course Registration API is running"
    }


app.include_router(student_routes.router)