"""Views for integrations module."""
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden, JsonResponse
from django.views.decorators.http import require_http_methods
from .models import N8NIntegration, WebhookLog
import logging
import requests
import json

logger = logging.getLogger(__name__)


@login_required
def integration_list(request):
    """List n8n integrations."""
    if request.user.role != 'admin':
        return HttpResponseForbidden("Acesso negado")
    
    integrations = N8NIntegration.objects.all().order_by('event_type')
    context = {'integrations': integrations}
    return render(request, 'integrations/integration_list.html', context)


@login_required
def webhook_log_list(request):
    """List webhook execution logs."""
    if request.user.role != 'admin':
        return HttpResponseForbidden("Acesso negado")
    
    logs = WebhookLog.objects.all().order_by('-created_at')
    status = request.GET.get('status', '')
    
    if status:
        logs = logs.filter(status=status)
    
    context = {
        'logs': logs[:500],
        'status_choices': WebhookLog.STATUS_CHOICES,
        'selected_status': status,
    }
    return render(request, 'integrations/webhook_log_list.html', context)


def send_webhook(event_type, payload):
    """Send webhook to n8n."""
    try:
        integration = N8NIntegration.objects.get(event_type=event_type, is_active=True)
    except N8NIntegration.DoesNotExist:
        logger.warning(f"No active integration found for event: {event_type}")
        return None
    
    webhook_log = WebhookLog.objects.create(
        integration=integration,
        payload=payload,
        status='pending'
    )
    
    try:
        response = requests.post(
            integration.webhook_url,
            json=payload,
            timeout=10,
            headers={'Content-Type': 'application/json'}
        )
        
        webhook_log.status = 'success' if response.status_code < 300 else 'failed'
        webhook_log.response_code = response.status_code
        webhook_log.response_body = response.text[:500]
        webhook_log.sent_at = timezone.now()
        
        logger.info(f"Webhook sent to {integration.event_type}: {response.status_code}")
    except Exception as e:
        webhook_log.status = 'failed'
        webhook_log.error_message = str(e)
        logger.error(f"Error sending webhook: {e}")
    
    webhook_log.save()
    return webhook_log


from django.utils import timezone
