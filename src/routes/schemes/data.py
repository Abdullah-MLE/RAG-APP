"""
This file defines the data scheme used in data.py
"""
# Import BaseModel from Pydantic to define the schema of the input data
from pydantic import BaseModel

# Import Optional from typing to make some fields optional
from typing import Optional


# This class defines the schema of the data received from the endpoint
class ProcessResponse(BaseModel):
    """
    The user must provide a 'file_id' of type str.
    Other fields like 'chunk_size', 'overlap_size', and 'do_reset' are optional.
    Default values are used if not provided.
    """

    file_id: str
    chunk_size: Optional[int] = 100
    overlap_size: Optional[int] = 20
    do_reset: Optional[int] = 0
