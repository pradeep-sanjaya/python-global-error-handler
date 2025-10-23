"""
Global exception handler module for FastAPI application.
"""
import logging
from fastapi import Request, status
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from exceptions import Exception1

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

async def exception1_handler(request: Request, exc: Exception1):
    """
    Handler for custom Exception1.
    
    Args:
        request: The FastAPI request object
        exc: The Exception1 instance
        
    Returns:
        JSONResponse: A JSON response with error details
    """
    logger.error(f"Exception1 occurred: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "status": "error",
            "message": exc.message,
            "error_type": "Exception1"
        }
    )

async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """
    Handler for FastAPI's RequestValidationError.
    
    Args:
        request: The FastAPI request object
        exc: The RequestValidationError instance
        
    Returns:
        JSONResponse: A JSON response with validation error details
    """
    logger.error(f"Validation error: {exc.errors()}")
    return JSONResponse(
        status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        content={
            "status": "error",
            "message": "Validation error",
            "error_type": "ValidationError",
            "details": exc.errors()
        }
    )

async def value_error_handler(request: Request, exc: ValueError):
    """
    Handler for standard ValueError.
    
    Args:
        request: The FastAPI request object
        exc: The ValueError instance
        
    Returns:
        JSONResponse: A JSON response with error details
    """
    logger.error(f"ValueError occurred: {str(exc)}")
    return JSONResponse(
        status_code=status.HTTP_400_BAD_REQUEST,
        content={
            "status": "error",
            "message": str(exc),
            "error_type": "ValueError"
        }
    )

async def generic_exception_handler(request: Request, exc: Exception):
    """
    Handler for generic exceptions.
    
    Args:
        request: The FastAPI request object
        exc: The Exception instance
        
    Returns:
        JSONResponse: A JSON response with error details
    """
    logger.error(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "status": "error",
            "message": "An unexpected error occurred",
            "error_type": "InternalServerError"
        }
    )

def register_exception_handlers(app):
    """
    Register all exception handlers with the FastAPI application.
    
    Args:
        app: The FastAPI application instance
    """
    # Register handlers for specific exception types
    app.exception_handler(Exception1)(exception1_handler)
    app.exception_handler(RequestValidationError)(validation_exception_handler)
    app.exception_handler(ValueError)(value_error_handler)
    app.exception_handler(Exception)(generic_exception_handler)
    
    logger.info("Global exception handlers registered")
