from fastapi import APIRouter
from dotenv import load_dotenv
import os


base_router = APIRouter(
    prefix="/api/v1",
    tags=["api_v1"]
)


# The function is async because FastAPI supports asynchronous endpoints,
# which helps handle many requests efficiently without blocking the server.
@base_router.get("/")
async def welcome():
    app_name = os.getenv("APP_NAME")
    app_version = os.getenv("APP_VERSION")

    return {
        "app_name": app_name,
        "app_version": app_version,
        "message": "Welcome to the RAG API!"
    }
