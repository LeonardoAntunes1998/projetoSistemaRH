"""Views for recruitment module."""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.http import require_http_methods
from django.db.models import Q, Count
from .models import Job, Candidate, Application, Interview
from ..org.models import ProcessStage
import logging

logger = logging.getLogger(__name__)


def can_edit_job(user):
    """Check if user can edit jobs."""
    return user.role in ['admin', 'rh_manager']


def can_manage_candidates(user):
    """Check if user can manage candidates."""
    return user.role in ['admin', 'rh_manager', 'rh_analyst']


@login_required
def job_list(request):
    """List all jobs."""
    if not can_manage_candidates(request.user):
        return HttpResponseForbidden("Acesso negado")
    
    jobs = Job.objects.all().order_by('-created_at')
    status = request.GET.get('status', '')
    
    if status:
        jobs = jobs.filter(status=status)
    
    context = {
        'jobs': jobs,
        'status_choices': Job.STATUS_CHOICES,
        'selected_status': status,
        'job_count': jobs.count(),
    }
    return render(request, 'recruitment/job_list.html', context)


@login_required
def job_detail(request, pk):
    """Detailed view of a job."""
    if not can_manage_candidates(request.user):
        return HttpResponseForbidden("Acesso negado")
    
    job = get_object_or_404(Job, pk=pk)
    applications = job.applications.all().order_by('-created_at')
    stages = ProcessStage.objects.all().order_by('order')
    
    context = {
        'job': job,
        'applications': applications,
        'stages': stages,
        'application_count': applications.count(),
        'can_edit': can_edit_job(request.user),
    }
    return render(request, 'recruitment/job_detail.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def job_create(request):
    """Create a new job."""
    if not can_edit_job(request.user):
        return HttpResponseForbidden("Acesso negado")
    
    if request.method == 'POST':
        from ..org.models import JobPosition, Department, Unit
        
        position = JobPosition.objects.get(pk=request.POST.get('position'))
        department = Department.objects.get(pk=request.POST.get('department'))
        unit = Unit.objects.get(pk=request.POST.get('unit'))
        
        job = Job.objects.create(
            title=request.POST.get('title'),
            position=position,
            department=department,
            unit=unit,
            description=request.POST.get('description'),
            requirements=request.POST.get('requirements'),
            vacancy_count=int(request.POST.get('vacancy_count', 1)),
            status='draft',
            created_by=request.user
        )
        logger.info(f"Job {job.id} created by {request.user.username}")
        return redirect('recruitment:job_detail', pk=job.pk)
    
    from ..org.models import JobPosition, Department, Unit
    context = {
        'positions': JobPosition.objects.all(),
        'departments': Department.objects.all(),
        'units': Unit.objects.all(),
    }
    return render(request, 'recruitment/job_form.html', context)


@login_required
def candidate_list(request):
    """List candidates."""
    if not can_manage_candidates(request.user):
        return HttpResponseForbidden("Acesso negado")
    
    candidates = Candidate.objects.all().order_by('-priority', '-created_at')
    search = request.GET.get('search', '')
    
    if search:
        candidates = candidates.filter(
            Q(first_name__icontains=search) |
            Q(last_name__icontains=search) |
            Q(email__icontains=search)
        )
    
    context = {
        'candidates': candidates,
        'search': search,
        'candidate_count': candidates.count(),
    }
    return render(request, 'recruitment/candidate_list.html', context)


@login_required
def candidate_detail(request, pk):
    """Detail view of a candidate."""
    if not can_manage_candidates(request.user):
        return HttpResponseForbidden("Acesso negado")
    
    candidate = get_object_or_404(Candidate, pk=pk)
    applications = candidate.applications.all().order_by('-created_at')
    
    context = {
        'candidate': candidate,
        'applications': applications,
    }
    return render(request, 'recruitment/candidate_detail.html', context)


@login_required
def application_detail(request, pk):
    """Detail of an application."""
    if not can_manage_candidates(request.user):
        return HttpResponseForbidden("Acesso negado")
    
    application = get_object_or_404(Application, pk=pk)
    interviews = application.interviews.all().order_by('-scheduled_at')
    stages = ProcessStage.objects.all().order_by('order')
    
    context = {
        'application': application,
        'interviews': interviews,
        'stages': stages,
        'status_choices': Application.STATUS_CHOICES,
    }
    return render(request, 'recruitment/application_detail.html', context)


@login_required
@require_http_methods(["POST"])
def application_status_change(request, pk):
    """Change application status."""
    if not can_manage_candidates(request.user):
        return JsonResponse({'error': 'Acesso negado'}, status=403)
    
    application = get_object_or_404(Application, pk=pk)
    new_status = request.POST.get('status')
    
    if new_status not in dict(Application.STATUS_CHOICES):
        return JsonResponse({'error': 'Status inválido'}, status=400)
    
    application.status = new_status
    application.save()
    
    logger.info(f"Application {pk} status changed to {new_status} by {request.user.username}")
    
    return JsonResponse({
        'success': True,
        'status': application.get_status_display()
    })
