import time
import logging

# Use the exact logger name from settings
logger = logging.getLogger('blog.middleware')

class RequestLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        # Record start time
        start_time = time.time()
        
        # Process the request
        response = self.get_response(request)
        
        # Calculate time taken in milliseconds
        time_taken = (time.time() - start_time) * 1000
        
        # Log the request details
        logger.info(
            f"{request.method} {request.path} - {time_taken:.2f}ms"
        )
        print(f"{request.method} {request.path} - {time_taken:.2f}ms")
        
        return response