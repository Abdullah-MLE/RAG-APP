# Import the superclass from BaseController file
from .BaseController import BaseController

# impoert the response status model
from models import ResponseStatus

from fastapi import UploadFile
import os

class ProjectController(BaseController):

    def __init__(self):
        # Call the __init__ method of the BaseController class
        # to initialize the parent and make all its variables available in DataController.
        super().__init__()

    # Gets or creates the directory path for a given project ID and returns it.
    def get_project_path(self, project_id: str):

        # Construct the full path to the project directory.
        project_dir = os.path.join(self.files_dir, project_id)

        if not os.path.exists(project_dir):
            # If it doesn't exist, create the directory.
            os.makedirs(project_dir)

        # Return the absolute path to the project directory.
        return project_dir