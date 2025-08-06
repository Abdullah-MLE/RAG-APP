# enums like a list
from enum import Enum

# Import settings and function to get them
from helpers.config import settings


# Define an Enum for processing file types
class ProcessingEnum(Enum):

    TXT = '.txt'
    PDF = '.pdf'