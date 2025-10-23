"""
Global exception handler module.
"""
import sys
import traceback
import logging
from exceptions import Exception1

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

logger = logging.getLogger(__name__)

class GlobalExceptionHandler:
    """
    A class that provides global exception handling capabilities.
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
    
    def handle_exception(self, exc_type, exc_value, exc_traceback):
        """
        Main exception handling method that delegates to specific handlers.
        
        Args:
            exc_type: The exception class
            exc_value: The exception instance
            exc_traceback: The traceback object
        
        Returns:
            bool: True if the exception was handled, False otherwise
        """
        # Find the most specific handler for this exception type
        handler = None
        for exc_class, handler_func in self.handlers.items():
            if issubclass(exc_type, exc_class):
                handler = handler_func
                break
        
        if handler:
            handler(exc_value, exc_traceback)
            return True
        else:
            # If no handler is found, log the exception and return False
            logger.error(f"Unhandled exception: {exc_type.__name__}")
            logger.error("".join(traceback.format_exception(exc_type, exc_value, exc_traceback)))
            return False
    
    def _handle_generic_exception(self, exc_value, exc_traceback):
        """
        Handler for generic exceptions.
        
        Args:
            exc_value: The exception instance
            exc_traceback: The traceback object
        """
        logger.error(f"Generic Exception: {str(exc_value)}")
        logger.error("".join(traceback.format_tb(exc_traceback)))
    
    def _handle_exception1(self, exc_value, exc_traceback):
        """
        Handler for Exception1.
        
        Args:
            exc_value: The exception instance
            exc_traceback: The traceback object
        """
        logger.error(f"Exception1 occurred: {exc_value.message}")
        logger.error("".join(traceback.format_tb(exc_traceback)))
    
    def _handle_value_error(self, exc_value, exc_traceback):
        """
        Handler for ValueError.
        
        Args:
            exc_value: The exception instance
            exc_traceback: The traceback object
        """
        logger.error(f"ValueError occurred: {str(exc_value)}")
        logger.error("".join(traceback.format_tb(exc_traceback)))

def install_global_exception_handler():
    """
    Install the global exception handler by setting sys.excepthook.
    
    Returns:
        GlobalExceptionHandler: The installed handler instance
    """
    handler = GlobalExceptionHandler()
    sys.excepthook = handler.handle_exception
    logger.info("Global exception handler installed")
    return handler
