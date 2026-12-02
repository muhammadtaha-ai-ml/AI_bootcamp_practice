from typing import Dict

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel


from app.routes import user_routes


app = FastAPI(title="BookShelf API")


@app.get("/")
def home():
    return {
        "message": "BookShelf API is running! Go to /docs"
    }


app.include_router(user_routes.router)