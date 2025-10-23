import logging
import json
import azure.functions as func
import sys
import os

# Add the parent directory to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from service import Service
from global_exception_handler import handle_exceptions

# Create a service instance
service = Service()

@handle_exceptions
def main(req: func.HttpRequest) -> func.HttpResponse:
    """
    HTTP trigger function that demonstrates successful execution.
    
    Args:
        req: The HTTP request
        
    Returns:
        func.HttpResponse: The HTTP response
    """
    logging.info('Python HTTP trigger function "success" processed a request.')
    
    # Call the service method with a valid value
    result = service.method1("valid_value")
    
    return func.HttpResponse(
        body=json.dumps(result),
        mimetype="application/json",
        status_code=200
    )
