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
    HTTP trigger function that demonstrates Exception1 being raised and handled.
    
    Args:
        req: The HTTP request
        
    Returns:
        func.HttpResponse: The HTTP response
    """
    logging.info('Python HTTP trigger function "exception1" processed a request.')
    
    # Get the value from the query parameters or request body
    value = req.params.get('value')
    if not value:
        try:
            req_body = req.get_json()
        except ValueError:
            pass
        else:
            value = req_body.get('value')
    
    # This will raise Exception1 if value is None or empty
    result = service.method1(value)
    
    return func.HttpResponse(
        body=json.dumps(result),
        mimetype="application/json",
        status_code=200
    )
