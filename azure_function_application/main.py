"""
Azure Function application with HTTP triggers that demonstrate global exception handling.
"""
import logging
import json
from azure.functions import Blueprint, HttpRequest, HttpResponse
from service import Service
from global_exception_handler import handle_exceptions

# Configure logging
logger = logging.getLogger("azure.functions")

# Create a Blueprint for this set of functions
app = Blueprint()

# Create a service instance
service = Service()

@app.route(route="success", auth_level="anonymous", methods=["GET", "POST"])
@app.function_name("success_function")
@handle_exceptions
def success_function(req: HttpRequest) -> HttpResponse:
    logger.info('Processing "success_function" request.')

    result = service.method1("valid_value")
    return HttpResponse(
        body=json.dumps(result),
        mimetype="application/json",
        status_code=200
    )


@app.route(route="exception1", auth_level="anonymous", methods=["GET", "POST"])
@app.function_name("exception1_function")
@handle_exceptions
def exception1_function(req: HttpRequest) -> HttpResponse:
    logger.info('Processing "exception1_function" request.')

    value = req.params.get('value')
    if not value:
        try:
            req_body = req.get_json()
            value = req_body.get('value')
        except ValueError:
            value = None

    result = service.method1(value)
    return HttpResponse(
        body=json.dumps(result),
        mimetype="application/json",
        status_code=200
    )


@app.route(route="value_error", auth_level="anonymous", methods=["GET", "POST"])
@app.function_name("value_error_function")
@handle_exceptions
def value_error_function(req: HttpRequest) -> HttpResponse:
    logger.info('Processing "value_error_function" request.')

    service.method2()  # Will raise ValueError
    return HttpResponse(
        body=json.dumps({"status": "success"}),
        mimetype="application/json",
        status_code=200
    )


@app.route(route="unhandled_error", auth_level="anonymous", methods=["GET", "POST"])
@app.function_name("unhandled_error_function")
@handle_exceptions
def unhandled_error_function(req: HttpRequest) -> HttpResponse:
    logger.info('Processing "unhandled_error_function" request.')

    # This will raise KeyError (unhandled type)
    response = {}
    result = response["non_existent_key"]

    return HttpResponse(
        body=json.dumps({"result": result}),
        mimetype="application/json",
        status_code=200
    )
