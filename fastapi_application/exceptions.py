"""
Custom exceptions for the FastAPI application.
"""
from fastapi import status

class Exception1(Exception):
    """
    Custom exception that extends the base Exception class.
    This can be used to represent specific error conditions in the application.
    
    Attributes:
        message: The error message
        status_code: The HTTP status code to return
    """
    def __init__(self, message="An Exception1 error occurred", status_code=status.HTTP_400_BAD_REQUEST):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)
