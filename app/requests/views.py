"""Views for internal requests module."""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden, JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from .models import InternalRequest, RequestApprovalFlow
from ..org.models import RequestType
import logging

logger = logging.getLogger(__name__)


@login_required
def request_list(request):
    """List requests for current user or all if manager."""
    if request.user.role in ['admin', 'rh_manager', 'rh_analyst']:
        requests = InternalRequest.objects.all()
    else:
        requests = InternalRequest.objects.filter(employee=request.user)
    
    status = request.GET.get('status', '')
    if status:
        requests = requests.filter(status=status)
    
    context = {
        'requests': requests.order_by('-created_at'),
        'status_choices': InternalRequest.STATUS_CHOICES,
        'selected_status': status,
    }
    return render(request, 'requests/request_list.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def request_create(request):
    """Create a new internal request."""
    if request.method == 'POST':
        request_type = RequestType.objects.get(pk=request.POST.get('request_type'))
        
        internal_request = InternalRequest.objects.create(
            employee=request.user,
            request_type=request_type,
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            start_date=request.POST.get('start_date') or None,
            end_date=request.POST.get('end_date') or None,
            days_requested=request.POST.get('days_requested') or None,
            status='submitted',
            submitted_at=timezone.now()
        )
        logger.info(f"Request {internal_request.id} created by {request.user.username}")
        return redirect('requests:request_detail', pk=internal_request.pk)
    
    context = {
        'request_types': RequestType.objects.all(),
    }
    return render(request, 'requests/request_form.html', context)


@login_required
def request_detail(request, pk):
    """Detail view of a request."""
    internal_request = get_object_or_404(InternalRequest, pk=pk)
    
    # Check permissions
    if internal_request.employee != request.user and request.user.role not in ['admin', 'rh_manager', 'rh_analyst']:
        return HttpResponseForbidden("Acesso negado")
    
    approval_flow = internal_request.approval_flow.all().order_by('order')
    
    context = {
        'internal_request': internal_request,
        'approval_flow': approval_flow,
        'can_approve': request.user.role in ['admin', 'rh_manager'],
    }
    return render(request, 'requests/request_detail.html', context)


@login_required
@require_http_methods(["POST"])
def request_approve(request, pk):
    """Approve a request."""
    if request.user.role not in ['admin', 'rh_manager']:
        return JsonResponse({'error': 'Acesso negado'}, status=403)
    
    internal_request = get_object_or_404(InternalRequest, pk=pk)
    internal_request.status = 'approved'
    internal_request.approved_by = request.user
    internal_request.approved_at = timezone.now()
    internal_request.save()
    
    logger.info(f"Request {pk} approved by {request.user.username}")
    return JsonResponse({'success': True})


@login_required
@require_http_methods(["POST"])
def request_reject(request, pk):
    """Reject a request."""
    if request.user.role not in ['admin', 'rh_manager']:
        return JsonResponse({'error': 'Acesso negado'}, status=403)
    
    internal_request = get_object_or_404(InternalRequest, pk=pk)
    internal_request.status = 'rejected'
    internal_request.rejection_reason = request.POST.get('rejection_reason', '')
    internal_request.save()
    
    logger.info(f"Request {pk} rejected by {request.user.username}")
    return JsonResponse({'success': True})
