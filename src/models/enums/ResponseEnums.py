# These enums define the different response types in the application.
# They are used to standardize the messages returned by the API.
from enum import Enum

# Import settings and function to get them
from helpers.config import settings

class ResponseStatus(Enum):

    FILE_VALIDATED_SUCCESS = "File validated successfully."
    FILE_TYPE_NOT_SUPPORTED = "File type not supported."
    FILE_SIZE_EXCEEDED = f"File size exceeds the limit."
    FILE_UPLOADE_SUCCESS = "File uploaded successfully."
    FILE_UPLOAD_FAILED = "File upload failed."
    
    PROCSSING_SUCCESS = "processing_success"
    PROCSSING_FAILED = "processing_failed"