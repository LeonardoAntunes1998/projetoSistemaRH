"""Models for internal requests (vacation, time off, etc)."""
from django.db import models
import uuid


class InternalRequest(models.Model):
    """Employee internal requests (vacation, time off, certificates, etc)."""
    
    STATUS_CHOICES = (
        ('draft', 'Rascunho'),
        ('submitted', 'Enviada'),
        ('approved', 'Aprovada'),
        ('rejected', 'Rejeitada'),
        ('in_progress', 'Em Andamento'),
        ('completed', 'Concluída'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    employee = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='internal_requests')
    request_type = models.ForeignKey('org.RequestType', on_delete=models.PROTECT)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    title = models.CharField(max_length=200)
    description = models.TextField()
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    days_requested = models.PositiveIntegerField(null=True, blank=True)
    attachments = models.FileField(upload_to='request_attachments/', null=True, blank=True)
    assigned_to = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_requests')
    approved_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_requests')
    rejection_reason = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    submitted_at = models.DateTimeField(null=True, blank=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Solicitação Interna'
        verbose_name_plural = 'Solicitações Internas'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.employee.get_full_name()} - {self.request_type.name}"


class RequestApprovalFlow(models.Model):
    """Approval flow for requests."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    request = models.ForeignKey(InternalRequest, on_delete=models.CASCADE, related_name='approval_flow')
    approver = models.ForeignKey('accounts.User', on_delete=models.PROTECT, related_name='approval_flows')
    order = models.PositiveIntegerField(default=0)
    status = models.CharField(max_length=20, choices=[('pending', 'Pendente'), ('approved', 'Aprovado'), ('rejected', 'Rejeitado')], default='pending')
    notes = models.TextField(blank=True, null=True)
    approved_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Fluxo de Aprovação'
        verbose_name_plural = 'Fluxos de Aprovação'
        ordering = ['order', 'created_at']
    
    def __str__(self):
        return f"Aprovação {self.order}: {self.request.title}"
