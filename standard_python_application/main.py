"""
Main application entry point that demonstrates the global exception handler.
"""
import logging
import sys
from service import Service
from global_exception_handler import install_global_exception_handler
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

def custom_exception1_handler(exc_value, exc_traceback):
    """
    A custom handler for Exception1 that can be registered with the global handler.
    
    Args:
        exc_value: The exception instance
        exc_traceback: The traceback object
    """
    logger.warning(f"Custom handler for Exception1: {exc_value.message}")
    logger.warning("This is a custom handler that was registered with the global handler")

def main():
    """
    Main function that demonstrates the global exception handler.
    """
    logger.info("Starting application...")
    
    # Install the global exception handler
    handler = install_global_exception_handler()
    
    # Optionally register a custom handler for Exception1
    # Uncomment the line below to use the custom handler instead of the default one
    # handler.register_handler(Exception1, custom_exception1_handler)
    
    # Create a service instance
    service = Service()
    
    try:
        # This will succeed
        logger.info("Calling method1 with a valid value...")
        result = service.method1("valid_value")
        logger.info(f"Result: {result}")
    except Exception as e:
        # This block should not execute because the global handler will catch the exception
        logger.error(f"This should not be reached: {str(e)}")
    
    # This will raise Exception1, which will be caught by the global handler
    logger.info("Calling method1 with None value to trigger Exception1...")
    service.method1(None)  # This will raise Exception1
    
    # The code continues execution because the global handler doesn't stop the program
    logger.info("This line will not be reached in normal execution flow")
    
    # This will raise ValueError, which will also be caught by the global handler
    logger.info("Calling method2 to trigger ValueError...")
    service.method2()  # This will raise ValueError
    
    logger.info("End of application")

if __name__ == "__main__":
    main()
