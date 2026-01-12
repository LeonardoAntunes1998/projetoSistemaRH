"""Views for auditing module."""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import AuditLog
import logging

logger = logging.getLogger(__name__)


@login_required
def audit_log_list(request):
    """List audit logs."""
    if request.user.role != 'admin':
        return HttpResponseForbidden("Acesso negado")
    
    logs = AuditLog.objects.all().order_by('-timestamp')
    
    # Filters
    action = request.GET.get('action', '')
    entity = request.GET.get('entity', '')
    user = request.GET.get('user', '')
    
    if action:
        logs = logs.filter(action=action)
    if entity:
        logs = logs.filter(entity__icontains=entity)
    if user:
        logs = logs.filter(user__username__icontains=user)
    
    context = {
        'logs': logs[:500],  # Limit to last 500
        'action_choices': AuditLog.ACTION_TYPES,
        'selected_action': action,
        'selected_entity': entity,
        'selected_user': user,
    }
    return render(request, 'auditing/audit_log_list.html', context)
