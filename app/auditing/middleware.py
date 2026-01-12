"""Middleware for audit logging."""
from .signals import log_action, get_client_ip
import logging

logger = logging.getLogger(__name__)


class AuditLoggingMiddleware:
    """Middleware to log user actions."""
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        response = self.get_response(request)
        
        # Log login/logout
        if request.path == '/accounts/login/' and request.method == 'POST':
            if response.status_code == 302:  # Successful login
                log_action(
                    request.user,
                    'login',
                    'User',
                    request.user.id,
                    request.user.username,
                    request=request
                )
        
        return response
