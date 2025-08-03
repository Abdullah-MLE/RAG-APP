from fastapi import APIRouter

base_router = APIRouter()

@base_router.get("/welcome")
def welcome():
    return {
        "message": "Hello World!"
    }
