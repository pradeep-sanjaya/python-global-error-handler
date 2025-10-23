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
    HTTP trigger function that demonstrates an unhandled exception being caught by the generic handler.
    
    Args:
        req: The HTTP request
        
    Returns:
        func.HttpResponse: The HTTP response
    """
    logging.info('Python HTTP trigger function "unhandled_error" processed a request.')
    
    # This will raise a KeyError which will be caught by the generic handler
    data = {}
    result = data["non_existent_key"]  # This will raise KeyError
    
    # This line will not be reached
    return func.HttpResponse(
        body=json.dumps({"result": result}),
        mimetype="application/json",
        status_code=200
    )
