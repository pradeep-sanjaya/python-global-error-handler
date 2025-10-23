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
    HTTP trigger function that demonstrates ValueError being raised and handled.
    
    Args:
        req: The HTTP request
        
    Returns:
        func.HttpResponse: The HTTP response
    """
    logging.info('Python HTTP trigger function "value_error" processed a request.')
    
    # This will raise ValueError
    service.method2()
    
    # This line will not be reached
    return func.HttpResponse(
        body=json.dumps({"status": "success", "message": "This should not be returned"}),
        mimetype="application/json",
        status_code=200
    )
