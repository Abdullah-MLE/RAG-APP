# Import BaseSettings from pydantic_settings to help get the app settings from environment file .env
from pydantic_settings import BaseSettings

# Define a class to store all app settings
class settings(BaseSettings):

    # These variables will get their values from environment variables or a .env file
    APP_NAME: str
    APP_VERSION: str
    OPENAI_API_KEY: str
    
    FILE_ALLOWED_TYPES: list
    FILE_MAX_SIZE_MB: int
    FILE_DEFAULT_CHUNK_SIZE: int

    MONGODB_URL: str
    MONGODB_DB_NAME:str

    # This inner class tells Pydantic to read variables from a file named ".env"
    class Config:
        env_file = ".env"

# This function creates and returns an instance of the settings class
def get_settings():
    return settings()