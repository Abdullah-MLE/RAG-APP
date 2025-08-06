# Import FastAPI tools for routing, dependencies, file upload and responses
from fastapi import APIRouter, Depends, UploadFile, status
from fastapi.responses import JSONResponse

# Import aiofiles to handle file chanking
import aiofiles

# Import logging for error handling
import logging

# Local
# Import settings and an instance of settings from helpers.config
from helpers.config import get_settings, settings

# import the DataController and ProcessController classes from controllers
from controllers import DataController, ProcessController

# Import ResponseStatus model for response messages
from models import ResponseStatus

# Import the ProcessRequest model from schemes
from .schemes.data import ProcessResponse



# Set up logging for error handling of the application
logger = logging.getLogger('uvicorn.error')


# Create a router for data-related endpoints
base_router = APIRouter(
    prefix="/api/v1/data",      # All routes here start with /api/v1/data
    tags=["api_v1", "data"]     # Tags for grouping in docs
)

"""
Endpoint to upload data files to a specific project.
"""
@base_router.get("/upload/{project_id}")
async def upload_data(project_id: str,                                 # git the Project ID from the URL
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
                   }
        )
    
    # Generate a unique filename for the uploaded file
    file_path, file_id = data_controller.generate_unique_filepath(orig_filename=file.filename, project_id=project_id)

    # Open the file asynchronously in write-binary mode
    try:
        async with aiofiles.open(file_path, 'wb') as f:

            # Read the file in chunks until the end
            while chunk := await file.read(app_settings.FILE_DEFAULT_CHUNK_SIZE):
                # Write each chunk to the destination file
                await f.write(chunk)

    except Exception as e:

        logger.error(f"Error while uploading file: {e}")


        return JSONResponse(
            status_code=status.HTTP_400_BAD_REQUEST,
            content={
                    "message": ResponseStatus().FILE_UPLOAD_FAILED.value,
                    }
        )
    
    # return a JSON response indicating success
    return JSONResponse(
        content={
            "message": result_signal,
            "file_id": file_id
        }
    )


"""
Endpoint to process a file in a specific project.
user will provide the project ID in the URL and file ID and other otional stuff in the request body.
we will use the ProcessController to read the file content
ant then use it agin to process the file content into chunks.
"""
@base_router.post("/process/{project_id}")
async def process_endpoint(project_id: str,
                           process_request: ProcessResponse):

    # getting the file_id, chunk_size, and overlap_size from the request body using the ProcessResponse model
    file_id = process_request.file_id
    chunk_size = process_request.chunk_size
    overlap_size = process_request.overlap_size


    # Create an instance of ProcessController with the project ID
    # This controller will handle the file processing logic
    process_controlle = ProcessController(project_id=project_id)

    # This will load the file content based on the file ID provided in the request
    file_content = process_controlle.get_file_content(file_id=file_id)

    # make chunks of the file content
    file_chunks = process_controlle.procces_file_content(file_content = file_content,
                                                                       file_id = file_id,
                                                                       chunk_size=chunk_size,
                                                                       overlap_size = overlap_size)
    
    # handle the case where file_chunks is None or empty
    if file_chunks is None or len(file_chunks) == 0:
        return JSONResponse(
            status_code = status.HTTP_400_BAD_REQUEST,
            content = {
                "signal": ResponseStatus.PROCSSING_FAILED.value
            })
    
    
    return file_chunks



