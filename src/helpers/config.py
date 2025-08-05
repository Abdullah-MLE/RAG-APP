# Import BaseSettings from pydantic_settings to help manage app settings from environment variables
from pydantic_settings import BaseSettings, SettingsConfigDict

# Define a class to store all app settings
class settings(BaseSettings):

    # These variables will get their values from environment variables or a .env file
    APP_NAME: str
    APP_VERSION: str
    OPENAI_API_KEY: str
    
    FILE_ALLOWED_TYPES: list
    FILE_MAX_SIZE_MB: int
    FILE_DEFAULT_CHUNK_SIZE: int

    # This inner class tells Pydantic to read variables from a file named ".env"
    class Config:
        env_file = ".env"

# This function creates and returns an instance of the settings class
def get_settings():
    return settings()