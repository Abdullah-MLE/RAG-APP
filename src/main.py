# Import FastAPI to create the web app
from fastapi import FastAPI

# Import the base, data routes
from routes import base, data

# Create a FastAPI app instance
app = FastAPI()

# Add the base routes
app.include_router(base.base_router)

# Add the data routes  
app.include_router(data.base_router)  
