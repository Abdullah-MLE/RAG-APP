# Import FastAPI to create the web app
from fastapi import FastAPI

# Import -Async IO Motor Client- from Motor to handel mongodb
from motor.motor_asyncio import AsyncIOMotorClient

# Local
# Import the base, data routes and the get_setting instance
from routes import base, data
from helpers.config import get_settings

# Create a FastAPI app instance
app = FastAPI()

# This event runs automatically when the FastAPI app starts.
# We use it to connect to the MongoDB database before handling any requests.
@app.on_event("startup")
async def startup_db_client():
    """
    This function initializes the MongoDB connection when the app starts.

    Steps:
    Get settings like DB URL and DB name from the config
    Create a Motor client using the MongoDB URL
    Connect to the specific database and store the connection inside the app instance
    """
    settings = get_settings()

    # Create a Motor client and connect it to the MongoDB server using the URL from settings
    app.mongo_conn = AsyncIOMotorClient(settings.MONGODB_URL)

    # Get the database by name from the connected client
    # and stores it in app.db_client so we can use it anywhere in the app
    app.db_client = app.mongo_conn[settings.MONGODB_DB_NAME]

# This event runs automatically when the app is shutting down.
# We use it to cleanly close the MongoDB connection to free resources.
@app.on_event("shutdown")
async def shutdown_db_client():
    app.mongo_conn.cloose()


# Add the base routes
app.include_router(base.base_router)

# Add the data routes  
app.include_router(data.base_router)  
