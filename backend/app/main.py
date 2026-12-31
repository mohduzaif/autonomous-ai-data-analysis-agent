# Import necessary modules
from fastapi import FastAPI

from app.api.routes.upload import router as upload_router
from app.api.routes.profile import router as profile_router


# Intialize the fastapi application
app = FastAPI(
    title="Autonomous AI Data Analysis Agent",
    description="An autonomous AI data analysis agent that can perform various data analysis tasks using AI models.",
    version="1.0.0"
)

# Register the upload API router
app.include_router(
    upload_router, 
    prefix="/api/v1/upload",
    tags=["File Upload"]
)

# Register the dataset profiling API router
app.include_router(
    profile_router, 
    prefix="/api/v1/profile",
    tags=["Dataset Profiling"]
)

# Define a root endpoint for the API
@app.get("/")   
async def root():
    return {
        "message": "Welcome to the Autonomous AI Data Analysis Agent!", 
        "status": "Backend is running successfully."
    }

# health check endpoint to verify the backend service is running
@app.get("/health")
async def health_check():
    return {
        "status": "Healthy",
        "message": "The backend is running smoothly.",
        "service": "AI Data Analysis Backend"
    }



