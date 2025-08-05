# Import FastAPI tools for routing, dependencies, and file upload
from fastapi import APIRouter, Depends, UploadFile, status
from fastapi.responses import JSONResponse

from models import ResponseStatus

# Import aiofiles to handle file chanking
import aiofiles

# Import settings and function to get them
from helpers.config import get_settings, settings

# import the DataController and DataController classes from controllers
from controllers import DataController, ProjectController


# Create a router for data-related endpoints
base_router = APIRouter(
    prefix="/api/v1/data",      # All routes here start with /api/v1/data
    tags=["api_v1", "data"]     # Tags for grouping in docs
)

# Endpoint to upload data for a specific project
@base_router.get("/upload/{project_id}")
async def upload_data(
                    project_id: str,                                  # git the Project ID from the URL
                    file: UploadFile = None,                          # Optional file to upload
                    app_settings: settings = Depends(get_settings)):  # Get app settings using dependency injection

    data_controller = DataController()

    # validate the file properties
    is_valid, result_signal = data_controller.validate_uploaded_file(file=file)

    # If the file is not valid, return an error response
    if not is_valid:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                    "message": result_signal,
                    "state": is_valid
                    }
        )
    
    # Generate a unique filename for the uploaded file
    file_path = data_controller.generate_unique_filename(orig_filename=file.filename, project_id=project_id)

    # Open the file asynchronously in write-binary mode
    try:
        async with aiofiles.open(file_path, 'wb') as f:

            # Read the file in chunks until the end
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                # Write each chunk to the destination file
                await f.write(chunk)

    except Exception as e:
        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                    "message": ResponseStatus().FILE_UPLOAD_FAILED.value,
                    "state": is_valid
                    }
        )
    
    # return a JSON response indicating success
    return JSONResponse(
        content={
            "message": result_signal,
            "state": is_valid
                }
    )

    