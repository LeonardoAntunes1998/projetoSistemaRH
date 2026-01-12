"""Views for contracts module."""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.views.decorators.http import require_http_methods
from .models import Contract, ContractOccurrence
import logging

logger = logging.getLogger(__name__)


@login_required
def contract_list(request):
    """List contracts."""
    if request.user.role not in ['admin', 'rh_manager', 'rh_analyst', 'contract_officer']:
        return HttpResponseForbidden("Acesso negado")
    
    contracts = Contract.objects.all().order_by('-start_date')
    status = request.GET.get('status', '')
    
    if status:
        contracts = contracts.filter(status=status)
    
    context = {
        'contracts': contracts,
        'status_choices': Contract.STATUS_CHOICES,
        'selected_status': status,
    }
    return render(request, 'contracts/contract_list.html', context)


@login_required
def contract_detail(request, pk):
    """Detail view of a contract."""
    if request.user.role not in ['admin', 'rh_manager', 'rh_analyst', 'contract_officer']:
        return HttpResponseForbidden("Acesso negado")
    
    contract = get_object_or_404(Contract, pk=pk)
    occurrences = contract.occurrences.all().order_by('-occurrence_date')
    
    context = {
        'contract': contract,
        'occurrences': occurrences,
        'can_edit': request.user.role in ['admin', 'rh_manager'],
        'can_register_occurrence': request.user.role in ['admin', 'rh_manager', 'contract_officer'],
    }
    return render(request, 'contracts/contract_detail.html', context)


@login_required
@require_http_methods(["GET", "POST"])
def occurrence_register(request, contract_pk):
    """Register an occurrence on a contract."""
    if request.user.role not in ['admin', 'rh_manager', 'contract_officer']:
        return HttpResponseForbidden("Acesso negado")
    
    contract = get_object_or_404(Contract, pk=contract_pk)
    
    if request.method == 'POST':
        occurrence = ContractOccurrence.objects.create(
            contract=contract,
            occurrence_type=request.POST.get('occurrence_type'),
            title=request.POST.get('title'),
            description=request.POST.get('description'),
            occurrence_date=request.POST.get('occurrence_date'),
            registered_by=request.user,
        )
        logger.info(f"Occurrence {occurrence.id} registered on contract {contract_pk} by {request.user.username}")
        return redirect('contracts:contract_detail', pk=contract_pk)
    
    context = {
        'contract': contract,
        'occurrence_types': ContractOccurrence.OCCURRENCE_TYPES,
    }
    return render(request, 'contracts/occurrence_form.html', context)
