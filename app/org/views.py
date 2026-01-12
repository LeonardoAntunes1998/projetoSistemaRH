"""Views for organizational module."""
from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .models import Department, JobPosition, Unit, DocumentType, ProcessStage, RequestType
import logging

logger = logging.getLogger(__name__)


@login_required
def org_dashboard(request):
    """Organization dashboard with statistics."""
    if request.user.role != 'admin':
        return HttpResponseForbidden("Acesso negado")
    
    context = {
        'department_count': Department.objects.count(),
        'position_count': JobPosition.objects.count(),
        'unit_count': Unit.objects.count(),
        'document_type_count': DocumentType.objects.count(),
    }
    return render(request, 'org/org_dashboard.html', context)


@login_required
def department_list(request):
    """List all departments."""
    if request.user.role != 'admin':
        return HttpResponseForbidden("Acesso negado")
    
    departments = Department.objects.all().order_by('name')
    context = {'departments': departments}
    return render(request, 'org/department_list.html', context)


@login_required
def unit_list(request):
    """List all units."""
    if request.user.role != 'admin':
        return HttpResponseForbidden("Acesso negado")
    
    units = Unit.objects.all().order_by('name')
    context = {'units': units}
    return render(request, 'org/unit_list.html', context)
