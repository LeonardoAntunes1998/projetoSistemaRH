"""Models for onboarding module."""
from django.db import models
import uuid


class OnboardingProcess(models.Model):
    """Onboarding process for new hires."""
    
    STATUS_CHOICES = (
        ('pending', 'Pendente'),
        ('in_progress', 'Em Andamento'),
        ('completed', 'Concluído'),
        ('delayed', 'Atrasado'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    employee = models.OneToOneField('accounts.User', on_delete=models.CASCADE, related_name='onboarding_process')
    job = models.ForeignKey('recruitment.Job', on_delete=models.SET_NULL, null=True, blank=True)
    application = models.ForeignKey('recruitment.Application', on_delete=models.SET_NULL, null=True, blank=True)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    assigned_to = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_onboardings')
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Processo de Onboarding'
        verbose_name_plural = 'Processos de Onboarding'
        ordering = ['-start_date']
    
    def __str__(self):
        return f"Onboarding: {self.employee.get_full_name()}"


class OnboardingChecklist(models.Model):
    """Checklist for onboarding process."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    process = models.ForeignKey(OnboardingProcess, on_delete=models.CASCADE, related_name='checklists')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    is_required = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Checklist de Onboarding'
        verbose_name_plural = 'Checklists de Onboarding'
        ordering = ['created_at']
    
    def __str__(self):
        return f"{self.process.employee.get_full_name()} - {self.title}"


class ChecklistItem(models.Model):
    """Individual items in an onboarding checklist."""
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    checklist = models.ForeignKey(OnboardingChecklist, on_delete=models.CASCADE, related_name='items')
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    responsible = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='responsible_items')
    is_completed = models.BooleanField(default=False)
    completion_date = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True)
    order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Item de Checklist'
        verbose_name_plural = 'Itens de Checklist'
        ordering = ['order', 'created_at']
    
    def __str__(self):
        status = "✓" if self.is_completed else "○"
        return f"{status} {self.name}"
