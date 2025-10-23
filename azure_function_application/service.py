"""
Service module that contains business logic for the Azure Function application.
"""
import logging
try:
    from .exceptions import Exception1
except ImportError:
    # Handle both package and direct imports
    from exceptions import Exception1

class Service:
    """
    Service class that contains methods which may raise exceptions.
    """
    
    def method1(self, value=None):
        """
        A method that performs some operation and may raise Exception1.
        
        Args:
            value: An optional parameter that determines if an exception is raised
            
        Returns:
            dict: A response with a success message if no exception is raised
            
        Raises:
            Exception1: If value is None or evaluates to False
        """
        if not value:
            # Instead of handling the exception here with try/except,
            # we'll let it propagate to be caught by the global handler
            raise Exception1(
                message="Value cannot be empty or False",
                status_code=400
            )
            
        return {"status": "success", "message": f"Method1 executed successfully with value: {value}"}
        
    def method2(self):
        """
        Another method that demonstrates a different type of exception.
        
        Raises:
            ValueError: A standard Python exception
        """
        # This will raise a standard ValueError that our global handler should also catch
        raise ValueError("This is a standard ValueError from method2")
