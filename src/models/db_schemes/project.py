"""
This file defines the data schema used in the project table in MongoDB.

Note:
MongoDB is a non-relational (NoSQL) database, so it does not enforce a schema by default.
However, we define a schema here using Pydantic to control and validate the data format
before saving it to the project table. This helps catch errors early and ensures consistent structure.
"""

# Import BaseModel and Field from Pydantic to define and validate the schema
from pydantic import BaseModel, Field, validator

# Import Optional for optional fields
from typing import Optional

# Import ObjectId from BSON (used by MongoDB) to define the _id type
from bson.objectid import ObjectId

class Project(BaseModel):
    _id: Optional[ObjectId]
    
    # project_id is required and must be at least 1 character long
    # You can find more validation options here: https://docs.pydantic.dev/latest/concepts/fields/#the-annotated-pattern
    project_id: str = Field(..., min_length=1)
    


    # Custom validator to make sure project_id is alphanumeric
    @validator('project_id')
    def validate_project_id(cls, value):
        """
        cls refers to the Project class itself.
        value is the actual value of project_id.

        This validator ensures the project_id only contains letters and numbers.
        """

        if not value.isalnum():
            raise ValueError("project_id must be alphanumeric")
        
        return value
    
    # Allow arbitrary types like ObjectId (which isn't a native Python type)
    class Config:
        arbitrary_types_allowed  = True
