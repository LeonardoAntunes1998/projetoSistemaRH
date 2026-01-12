"""Models for contracts management."""
from django.db import models
import uuid


class Contract(models.Model):
    """Employee contracts."""
    
    CONTRACT_TYPES = (
        ('permanent', 'Permanente'),
        ('temporary', 'Temporário'),
        ('intern', 'Estagiário'),
        ('contractor', 'Contratado'),
    )
    
    STATUS_CHOICES = (
        ('draft', 'Rascunho'),
        ('active', 'Ativo'),
        ('suspended', 'Suspenso'),
        ('terminated', 'Encerrado'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    employee = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='contracts')
    job_position = models.ForeignKey('org.JobPosition', on_delete=models.SET_NULL, null=True, blank=True)
    department = models.ForeignKey('org.Department', on_delete=models.PROTECT)
    unit = models.ForeignKey('org.Unit', on_delete=models.PROTECT)
    contract_type = models.CharField(max_length=20, choices=CONTRACT_TYPES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    salary = models.DecimalField(max_digits=12, decimal_places=2)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    contract_document = models.FileField(upload_to='contracts/', null=True, blank=True)
    notes = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='created_contracts')
    approved_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='approved_contracts')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Contrato'
        verbose_name_plural = 'Contratos'
        ordering = ['-start_date']
    
    def __str__(self):
        return f"Contrato: {self.employee.get_full_name()} ({self.get_contract_type_display()})"


class ContractOccurrence(models.Model):
    """Occurrences/incidents registered against contracts."""
    
    OCCURRENCE_TYPES = (
        ('missing_document', 'Documento Faltante'),
        ('pending_action', 'Ação Pendente'),
        ('employee_absent', 'Colaborador Ausente'),
        ('issue', 'Problema'),
        ('note', 'Anotação'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    contract = models.ForeignKey(Contract, on_delete=models.CASCADE, related_name='occurrences')
    occurrence_type = models.CharField(max_length=20, choices=OCCURRENCE_TYPES)
    title = models.CharField(max_length=200)
    description = models.TextField()
    occurrence_date = models.DateField()
    registered_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='registered_occurrences')
    is_resolved = models.BooleanField(default=False)
    resolution_date = models.DateField(null=True, blank=True)
    resolution_notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Ocorrência de Contrato'
        verbose_name_plural = 'Ocorrências de Contrato'
        ordering = ['-occurrence_date']
    
    def __str__(self):
        return f"{self.contract.employee.get_full_name()} - {self.get_occurrence_type_display()}"
