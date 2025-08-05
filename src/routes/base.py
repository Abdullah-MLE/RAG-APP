# Import APIRouter and Depends from FastAPI
# to help create API routes and use dependency injection
from fastapi import APIRouter, Depends
import os
# Import the function and class for getting app settings from the config file
from helpers.config import get_settings, settings

# Create a router for API version 1, with a URL prefix and a tag for grouping
base_router = APIRouter(
    prefix="/api/v1",    # All routes here will start with /api/v1
    tags=["api_v1"]      # This tag helps organize routes in the docs
)

# Define a GET endpoint at "/"
@base_router.get("/")
async def welcome(app_settings: settings = Depends(get_settings)):

    # Get app name and version from settings
    app_name = app_settings.APP_NAME
    app_version = app_settings.APP_VERSION

    # Return app info and welcome message
    return {
        "app_name": app_name,
        "app_version": app_version,
        "message": "Welcome to the RAG API!"
    }
