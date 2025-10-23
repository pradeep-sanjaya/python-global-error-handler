"""
FastAPI application entry point that demonstrates the global exception handler.
"""
import logging
from fastapi import FastAPI, Depends, Query
from pydantic import BaseModel
from service import Service
from global_exception_handler import register_exception_handlers
from exceptions import Exception1

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title="Global Exception Handler Demo",
    description="A demo of global exception handling in FastAPI",
    version="1.0.0"
)

# Register global exception handlers
register_exception_handlers(app)

# Create a service instance
service = Service()

# Define request and response models
class ValueRequest(BaseModel):
    value: str = None

class ValueResponse(BaseModel):
    status: str
    message: str

@app.get("/")
async def root():
    """
    Root endpoint that returns a welcome message.
    """
    return {"message": "Welcome to the Global Exception Handler Demo"}

@app.get("/success")
async def success_endpoint():
    """
    Endpoint that demonstrates successful execution.
    """
    result = service.method1("valid_value")
    return result

@app.get("/exception1")
async def exception1_endpoint(value: str = Query(None, description="Value to pass to method1")):
    """
    Endpoint that demonstrates Exception1 being raised and handled.
    """
    # This will raise Exception1 if value is None or empty
    result = service.method1(value)
    return result

@app.get("/value-error")
async def value_error_endpoint():
    """
    Endpoint that demonstrates ValueError being raised and handled.
    """
    # This will raise ValueError
    service.method2()
    # This line will not be reached
    return {"status": "success", "message": "This should not be returned"}

@app.post("/process")
async def process_endpoint(request: ValueRequest):
    """
    Endpoint that demonstrates validation errors being handled.
    """
    # This will raise Exception1 if value is None or empty
    result = service.method1(request.value)
    return result

@app.get("/unhandled-error")
async def unhandled_error_endpoint():
    """
    Endpoint that demonstrates an unhandled exception being caught by the generic handler.
    """
    # This will raise a KeyError which will be caught by the generic handler
    data = {}
    result = data["non_existent_key"]  # This will raise KeyError
    return {"result": result}

if __name__ == "__main__":
    import uvicorn
    logger.info("Starting FastAPI application...")
    uvicorn.run(app, host="0.0.0.0", port=8000)
