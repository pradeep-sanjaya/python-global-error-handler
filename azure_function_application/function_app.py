import azure.functions as func
from azure.functions import FunctionApp
from main import app as blueprint

# Create the function app and register the blueprint
app = FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)
app.register_functions(blueprint)