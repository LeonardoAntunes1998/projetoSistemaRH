"""Models for n8n integrations."""
from django.db import models
import uuid


class N8NIntegration(models.Model):
    """N8N webhook integration configuration."""
    
    EVENT_TYPES = (
        ('job_created', 'Vaga Criada'),
        ('job_status_changed', 'Status da Vaga Alterado'),
        ('application_status_changed', 'Status de Candidatura Alterado'),
        ('candidate_registered', 'Candidato Registrado'),
        ('interview_scheduled', 'Entrevista Agendada'),
        ('onboarding_started', 'Onboarding Iniciado'),
        ('onboarding_pending', 'Onboarding Pendente'),
        ('document_required', 'Documento Requerido'),
        ('request_created', 'Solicitação Criada'),
        ('request_status_changed', 'Status de Solicitação Alterado'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    event_type = models.CharField(max_length=50, choices=EVENT_TYPES, unique=True)
    webhook_url = models.URLField()
    is_active = models.BooleanField(default=True)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Integração N8N'
        verbose_name_plural = 'Integrações N8N'
        ordering = ['event_type']
    
    def __str__(self):
        return f"{self.get_event_type_display()}"


class WebhookLog(models.Model):
    """Log of webhook calls sent to n8n."""
    
    STATUS_CHOICES = (
        ('pending', 'Pendente'),
        ('sent', 'Enviado'),
        ('success', 'Sucesso'),
        ('failed', 'Falha'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    integration = models.ForeignKey(N8NIntegration, on_delete=models.CASCADE, related_name='webhook_logs')
    payload = models.JSONField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    response_code = models.PositiveIntegerField(null=True, blank=True)
    response_body = models.TextField(blank=True, null=True)
    error_message = models.TextField(blank=True, null=True)
    attempts = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        verbose_name = 'Log de Webhook'
        verbose_name_plural = 'Logs de Webhook'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Webhook: {self.integration.get_event_type_display()} - {self.status}"
