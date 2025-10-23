# Global Error Handler Examples

This repository contains examples of implementing global error handlers in Python applications to avoid repetitive try-except blocks throughout the codebase.

## Examples

### Standard Python Application

This example demonstrates a global exception handler in a standard Python application.

#### Structure

- `exceptions.py`: Defines custom exceptions
- `service.py`: Contains business logic that may raise exceptions
- `global_exception_handler.py`: Implements the global exception handler
- `main.py`: Entry point that registers and uses the global exception handler

#### How it works

1. The global exception handler is registered by setting `sys.excepthook`
2. When an exception is raised anywhere in the application, it's caught by the global handler
3. The handler delegates to specific handlers based on the exception type
4. Custom handlers can be registered for specific exception types

#### Running the example

```bash
cd standard_python_application
python main.py
```

### FastAPI Application

This example demonstrates global exception handling in a FastAPI web application.

#### Structure

- `exceptions.py`: Defines custom exceptions with HTTP status codes
- `service.py`: Contains business logic that may raise exceptions
- `global_exception_handler.py`: Implements exception handlers for FastAPI
- `main.py`: FastAPI application that registers the global exception handlers
- `requirements.txt`: Dependencies for the FastAPI application

#### How it works

1. Exception handlers are registered with the FastAPI app using `app.exception_handler()`
2. When an exception is raised in any endpoint, it's caught by the appropriate handler
3. The handler returns a properly formatted JSON response with the appropriate HTTP status code
4. Different handlers can be defined for different exception types

#### Running the example

```bash
cd fastapi_application
pip install -r requirements.txt
uvicorn main:app --reload
```

Then visit:
- http://localhost:8000/ - Welcome page
- http://localhost:8000/success - Successful execution
- http://localhost:8000/exception1 - Triggers Exception1
- http://localhost:8000/value-error - Triggers ValueError
- http://localhost:8000/unhandled-error - Triggers an unhandled exception

### Azure Function Application

This example demonstrates global exception handling in an Azure Function application.

#### Structure

- `exceptions.py`: Defines custom exceptions with HTTP status codes
- `service.py`: Contains business logic that may raise exceptions
- `global_exception_handler.py`: Implements the decorator-based exception handler
- `function_app.py`: Azure Function app with HTTP trigger functions
- `host.json`: Configuration for the Azure Function app
- Function directories with `function.json` files for each HTTP trigger
- `requirements.txt`: Dependencies for the Azure Function app

#### How it works

1. A decorator `@handle_exceptions` is used to wrap Azure Functions
2. When an exception is raised in any function, it's caught by the decorator
3. The decorator delegates to the appropriate handler based on the exception type
4. The handler returns a properly formatted HTTP response with the appropriate status code

#### Running the example

There are multiple ways to run the Azure Function example:

##### Option 1: Using Azure Functions Core Tools

If you have the Azure Functions Core Tools installed:

```bash
cd azure_function_application
func start
```

##### Option 2: Using the provided example script

A simple example script is included to demonstrate the global exception handler without needing Azure Functions:

```bash
cd azure_function_application
python run_example.py
```

This script will test all error handling scenarios and show the responses that would be returned.

##### Option 3: Deploy to Azure

You can deploy this example to Azure Functions using the Azure CLI or Visual Studio Code Azure Functions extension.

##### Testing endpoints

When running with Azure Functions Core Tools, visit:
- http://localhost:7071/api/success - Successful execution
- http://localhost:7071/api/exception1 - Triggers Exception1
- http://localhost:7071/api/value_error - Triggers ValueError
- http://localhost:7071/api/unhandled_error - Triggers an unhandled exception

## Key Benefits of Global Error Handling

1. **Centralized error handling**: All error handling logic is in one place
2. **Consistent error responses**: Ensures all errors are handled in a consistent way
3. **Reduced code duplication**: Eliminates repetitive try-except blocks
4. **Separation of concerns**: Business logic doesn't need to handle exceptions
5. **Easier maintenance**: Changes to error handling only need to be made in one place

## Implementation Notes

### Standard Python Application

- Uses `sys.excepthook` to catch unhandled exceptions
- Provides a registry for mapping exception types to handler functions
- Allows for custom handlers to be registered

### FastAPI Application

- Uses FastAPI's exception handler mechanism
- Returns appropriate HTTP status codes and JSON responses
- Handles validation errors automatically
- Provides consistent error response format

### Azure Function Application

- Uses a decorator pattern to wrap Azure Functions
- Handles exceptions and returns appropriate HTTP responses
- Provides a registry for mapping exception types to handler functions
- Integrates with Azure Functions logging
