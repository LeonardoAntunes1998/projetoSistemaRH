"""Views for documents module."""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_http_methods
from .models import Document, DocumentTemplate
from ..org.models import DocumentType
import logging

logger = logging.getLogger(__name__)


@login_required
def document_list(request):
    """List documents for current user or all if manager."""
    if request.user.role in ['admin', 'rh_manager', 'rh_analyst']:
        documents = Document.objects.all()
    else:
        documents = Document.objects.filter(user=request.user)
    
    status = request.GET.get('status', '')
    if status:
        documents = documents.filter(status=status)
    
    context = {
        'documents': documents.order_by('-created_at'),
        'status_choices': Document.STATUS_CHOICES,
        'selected_status': status,
    }
    return render(request, 'documents/document_list.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def document_upload(request):
    """Upload a new document."""
    if request.method == 'POST':
        document_type = DocumentType.objects.get(pk=request.POST.get('document_type'))
        file = request.FILES.get('file')
        
        document = Document.objects.create(
            user=request.user,
            document_type=document_type,
            file=file,
            status='submitted'
        )
        logger.info(f"Document {document.id} uploaded by {request.user.username}")
        return redirect('documents:document_list')
    
    context = {
        'document_types': DocumentType.objects.all(),
    }
    return render(request, 'documents/document_upload.html', context)


@login_required
def document_detail(request, pk):
    """Document detail view."""
    document = get_object_or_404(Document, pk=pk)
    
    # Check permissions
    if document.user != request.user and request.user.role not in ['admin', 'rh_manager', 'rh_analyst']:
        return HttpResponseForbidden("Acesso negado")
    
    context = {'document': document}
    return render(request, 'documents/document_detail.html', context)
