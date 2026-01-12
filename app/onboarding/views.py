"""Views for onboarding module."""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden, JsonResponse
from django.views.decorators.http import require_http_methods
from .models import OnboardingProcess, OnboardingChecklist, ChecklistItem
import logging

logger = logging.getLogger(__name__)


@login_required
def onboarding_list(request):
    """List onboarding processes."""
    if request.user.role not in ['admin', 'rh_manager', 'rh_analyst']:
        return HttpResponseForbidden("Acesso negado")
    
    onboardings = OnboardingProcess.objects.all().order_by('-start_date')
    status = request.GET.get('status', '')
    
    if status:
        onboardings = onboardings.filter(status=status)
    
    context = {
        'onboardings': onboardings,
        'status_choices': OnboardingProcess.STATUS_CHOICES,
        'selected_status': status,
    }
    return render(request, 'onboarding/onboarding_list.html', context)


@login_required
def onboarding_detail(request, pk):
    """Detail view of onboarding process."""
    if request.user.role not in ['admin', 'rh_manager', 'rh_analyst']:
        return HttpResponseForbidden("Acesso negado")
    
    onboarding = get_object_or_404(OnboardingProcess, pk=pk)
    checklists = onboarding.checklists.all()
    
    context = {
        'onboarding': onboarding,
        'checklists': checklists,
    }
    return render(request, 'onboarding/onboarding_detail.html', context)


@login_required
@require_http_methods(["POST"])
def checklist_item_toggle(request, pk):
    """Toggle completion status of a checklist item."""
    if request.user.role not in ['admin', 'rh_manager', 'rh_analyst']:
        return JsonResponse({'error': 'Acesso negado'}, status=403)
    
    item = get_object_or_404(ChecklistItem, pk=pk)
    item.is_completed = not item.is_completed
    
    if item.is_completed:
        from django.utils import timezone
        item.completion_date = timezone.now()
    else:
        item.completion_date = None
    
    item.save()
    logger.info(f"Checklist item {pk} toggled by {request.user.username}")
    
    return JsonResponse({
        'success': True,
        'is_completed': item.is_completed,
    })
