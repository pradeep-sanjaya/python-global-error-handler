"""
Global exception handler module for Azure Function application.
"""
import logging
import traceback
import json
import azure.functions as func
from azure.functions import HttpRequest, HttpResponse
from functools import wraps

try:
    from .exceptions import Exception1
except ImportError:
    # Handle both package and direct imports
    from exceptions import Exception1

# Configure logging
logger = logging.getLogger("azure.functions")

class GlobalExceptionHandler:
    """
    A class that provides global exception handling capabilities for Azure Functions.
    """
    
    def __init__(self):
        """
        Initialize the exception handler with default handlers.
        """
        # Dictionary mapping exception types to handler functions
        self.handlers = {
            Exception: self._handle_generic_exception,
            Exception1: self._handle_exception1,
            ValueError: self._handle_value_error,
        }
    
    def register_handler(self, exception_type, handler_func):
        """
        Register a custom handler for a specific exception type.
        
        Args:
            exception_type: The exception class to handle
            handler_func: The function that will handle the exception
        """
        self.handlers[exception_type] = handler_func
    
    def handle_exception(self, exc):
        """
        Main exception handling method that delegates to specific handlers.
        
        Args:
            exc: The exception instance
        
        Returns:
            HttpResponse: An HTTP response with error details
        """
        exc_type = type(exc)
        
        # Find the most specific handler for this exception type
        handler = None
        for exc_class, handler_func in self.handlers.items():
            if issubclass(exc_type, exc_class):
                handler = handler_func
                break
        
        if handler:
            return handler(exc)
        else:
            # If no handler is found, use the generic handler
            return self._handle_generic_exception(exc)
    
    def _handle_generic_exception(self, exc):
        """
        Handler for generic exceptions.
        
        Args:
            exc: The exception instance
            
        Returns:
            HttpResponse: An HTTP response with error details
        """
        logger.error(f"Generic Exception: {str(exc)}")
        logger.error(traceback.format_exc())
        
        return HttpResponse(
            body=json.dumps({
                "status": "error",
                "message": "An internal server error occurred",
                "error_type": exc.__class__.__name__
            }),
            mimetype="application/json",
            status_code=500
        )
    
    def _handle_exception1(self, exc):
        """
        Handler for Exception1.
        
        Args:
            exc: The Exception1 instance
            
        Returns:
            HttpResponse: An HTTP response with error details
        """
        logger.error(f"Exception1 occurred: {exc.message}")
        logger.error(traceback.format_exc())
        
        return HttpResponse(
            body=json.dumps({
                "status": "error",
                "message": exc.message,
                "error_type": "Exception1"
            }),
            mimetype="application/json",
            status_code=exc.status_code
        )
    
    def _handle_value_error(self, exc):
        """
        Handler for ValueError.
        
        Args:
            exc: The ValueError instance
            
        Returns:
            HttpResponse: An HTTP response with error details
        """
        logger.error(f"ValueError occurred: {str(exc)}")
        logger.error(traceback.format_exc())
        
        return HttpResponse(
            body=json.dumps({
                "status": "error",
                "message": str(exc),
                "error_type": "ValueError"
            }),
            mimetype="application/json",
            status_code=400
        )

# Create a singleton instance of the handler
exception_handler = GlobalExceptionHandler()

def handle_exceptions(func):
    @wraps(func)
    def wrapper(req: HttpRequest) -> HttpResponse:
        try:
            return func(req)
        except Exception as e:
            # Handle exception using the global exception handler
            return exception_handler.handle_exception(e)
    return wrapper
