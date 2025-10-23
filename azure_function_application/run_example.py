"""
Simple script to demonstrate the global exception handler without needing Azure Functions Core Tools.
"""
import logging
from service import Service
from global_exception_handler import exception_handler

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def main():
    """
    Main function that demonstrates the global exception handler.
    """
    logger.info("Starting example application...")
    
    # Create a service instance
    service = Service()
    
    # Test successful case
    logger.info("=== Testing successful case ===")
    try:
        result = service.method1("valid_value")
        logger.info(f"Result: {result}")
    except Exception as e:
        logger.error(f"This should not be reached: {str(e)}")
    
    # Test Exception1 case
    logger.info("\n=== Testing Exception1 case ===")
    try:
        service.method1(None)  # This will raise Exception1
    except Exception as e:
        # Simulate what the decorator would do
        response = exception_handler.handle_exception(e)
        logger.info(f"Exception handled: {type(e).__name__}")
        logger.info(f"Response status code: {response.status_code}")
        logger.info(f"Response body: {response.get_body().decode('utf-8')}")
    
    # Test ValueError case
    logger.info("\n=== Testing ValueError case ===")
    try:
        service.method2()  # This will raise ValueError
    except Exception as e:
        # Simulate what the decorator would do
        response = exception_handler.handle_exception(e)
        logger.info(f"Exception handled: {type(e).__name__}")
        logger.info(f"Response status code: {response.status_code}")
        logger.info(f"Response body: {response.get_body().decode('utf-8')}")
    
    # Test unhandled error case
    logger.info("\n=== Testing unhandled error case ===")
    try:
        data = {}
        result = data["non_existent_key"]  # This will raise KeyError
    except Exception as e:
        # Simulate what the decorator would do
        response = exception_handler.handle_exception(e)
        logger.info(f"Exception handled: {type(e).__name__}")
        logger.info(f"Response status code: {response.status_code}")
        logger.info(f"Response body: {response.get_body().decode('utf-8')}")
    
    logger.info("\nExample completed.")

if __name__ == "__main__":
    main()
