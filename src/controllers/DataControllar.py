# Import the superclass from BaseController file
from .BaseController import BaseController

# Import the ProjectController to access get_project_path function
from .ProjectController import ProjectController

# impoert the response status model
from models import ResponseStatus

# Import FastAPI tools for file upload
from fastapi import UploadFile

# Import regular expressions for 
import os, re


class DataController(BaseController):
    def __init__(self):
        # Call the __init__ method of the BaseController class
        # to initialize the parent and make all its variables available in DataController.
        super().__init__()

        # Variable to convert from MB to bytes
        self.size_scaler = 1048576  # 1 MB in bytes (1024 * 1024)


    # The function that validates the incoming file against predefined settings, returns T, F.
    def validate_uploaded_file(self, file: UploadFile):

        # If the file type is not among the allowed types, return False.
        if file.content_type not in self.app_settings.FILE_ALLOWED_TYPES:
            return False, ResponseStatus.FILE_TYPE_NOT_SUPPORTED.value

        # If the file size exceeds the allowed limit, return False.
        if file.size > self.app_settings.FILE_MAX_SIZE_MB * self.size_scaler:
            return False, ResponseStatus.FILE_SIZE_EXCEEDED.value

        # If all conditions are met, return True.
        return True, ResponseStatus.FILE_UPLOADE_SUCCESS.value
    


    # Function to generate a unique filename for the uploaded file
    def generate_unique_filepath(self, orig_filename: str, project_id: str):

        # Generate a random unique string to use in the filename
        random_key = self.generate_unique_string()

        # Get the path of the working project folder using the project ID
        project_path = ProjectController().get_project_path(project_id=project_id)

        # Clean the original filename (remove special characters or unwanted parts)
        cleaned_filename = self.get_clean_file_name(orig_file_name=orig_filename)

        # Combine project path, random key, and cleaned filename to form the new file path
        new_file_path = os.path.join(project_path, random_key + "_" + cleaned_filename)

        # If a file with the same name already exists, keep generating a new unique key until a unique filename is found
        while os.path.exists(new_file_path):
            random_key = self.generate_unique_string()
            new_file_path = os.path.join(project_path, random_key + "_" + cleaned_filename)

        # Return the final unique file path
        return new_file_path, random_key + "_" + cleaned_filename


    def get_clean_file_name(self, orig_file_name: str):

        # remove any special characters, except underscore and .
        cleaned_file_name = re.sub(r'[^\w.]', '', orig_file_name.strip())

        # replace spaces with underscore
        cleaned_file_name = cleaned_file_name.replace(" ", "_")

        return cleaned_file_name