# Import the function and class for getting app settings from the config file
from helpers.config import get_settings, settings
import os, random, string


class BaseController:
    def __init__(self):

        self.app_settings = get_settings()

        # Set the base path to the directory of this file
        # I use this to know the location of the files folder so I can use it in
        self.base_path = os.path.dirname( os.path.dirname(__file__) )
        self.files_dir = os.path.join(self.base_path, "assets", "files")
    
    # Function to generate a unique filename for the uploaded file
    def generate_unique_string(self, length: int = 12):
        return ''.join(random.choices(string.ascii_lowercase + string.digits, k=length))