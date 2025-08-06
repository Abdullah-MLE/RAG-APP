"""
This file is responsible for handling file processing logic.
It is used by the FastAPI endpoint when a user uploads a file or wants to process its content.
"""

# Import loaders to open and process files as LangChain objects
from langchain_community.document_loaders import TextLoader, PyMuPDFLoader

# Import text splitter for breaking documents into chunks
from langchain_text_splitters import RecursiveCharacterTextSplitter

import os

# Local
# Import the ProcessingEnum to check file extensions
from models import ProcessingEnum

# Import the superclass from BaseController file and ProjectController
from .BaseController import BaseController
from .ProjectController import ProjectController


"""
The ProcessController handles all logic related to file processing.

it can:
Detect file type
lode the correct loader based on file type
load file content
Split loaded content into chunks for further use (e.g., vector storage)
"""
class ProcessController(BaseController):

    def __init__(self, project_id: str):

        # Initialize parent controller
        super().__init__()

        # Store project ID and determine the full path to the project's folder
        self.project_id = project_id
        self.project_path = ProjectController().get_project_path(project_id=self.project_id)


    def get_file_extention(self, file_id: str):
        return os.path.splitext(file_id)[-1]
    

    # This method returns the correct loader based on the file type (e.g., PDF or TXT).
    # Loaders convert raw files into LangChain document objects that we can process later.
    def get_file_loader(self, file_id: str):

        file_ext = self.get_file_extention(file_id=file_id)

        file_path = os.path.join(self.project_path, file_id)

        if file_ext == ProcessingEnum.TXT.value:
            return TextLoader(file_path, encoding='utf-8')

        if file_ext == ProcessingEnum.PDF.value:
            return PyMuPDFLoader(file_path)
        
        return None


    def get_file_content(self, file_id: str):
        
        # Load the file content using the appropriate loader
        loader = self.get_file_loader(file_id = file_id)
        return loader.load()
    

    """
    embeddings
    Split the file content into chunks using a recursive text splitter
    This is useful for processing large documents in small parts
    this method takes the file content and it is expected to be a json list of
    {
        "page_content": "text content of the file",
        "metadata": {
            "source": "file_path"
        }
        "type": "file_type"
    }

    and returns a list of chunks with metadata as
    {
        "page_content": "chunked text content",
        "metadata": {
            "source": "file_path",
        }
        "type": "file_type"
    }

    """
    def procces_file_content(self, file_content: list,
                             file_id: str,
                             chunk_size: int=100,
                             overlap_size: int=20):
        
        # create a text splitter instance with the specified chunk size and overlap size
        # Recursive Character Text Splitter is used to split the text into smaller chunks
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size,
                                                       chunk_overlap=overlap_size,
                                                       length_function=len,
        )

        file_content_texts = [
            rec.page_content
            for rec in file_content
        ]

        file_content_metadata = [
            rec.metadata
            for rec in file_content
        ]

        # Use the text splitter to create chunks from the loaded content
        chaunks = text_splitter.create_documents(
            file_content_texts,
            metadatas = file_content_metadata
        )

        return chaunks