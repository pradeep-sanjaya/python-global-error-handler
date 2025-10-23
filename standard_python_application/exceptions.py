"""
Custom exceptions for the application.
"""

class Exception1(Exception):
    """
    Custom exception that extends the base Exception class.
    This can be used to represent specific error conditions in the application.
    """
    def __init__(self, message="An Exception1 error occurred", *args, **kwargs):
        self.message = message
        super().__init__(self.message, *args, **kwargs)
