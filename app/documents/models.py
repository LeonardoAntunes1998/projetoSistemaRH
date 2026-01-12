"""Models for documents module."""
from django.db import models
from django.core.validators import FileExtensionValidator
import uuid


class Document(models.Model):
    """Documents (CVs, certifications, etc)."""
    
    STATUS_CHOICES = (
        ('pending', 'Pendente'),
        ('submitted', 'Enviado'),
        ('validated', 'Validado'),
        ('rejected', 'Rejeitado'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='documents')
    document_type = models.ForeignKey('org.DocumentType', on_delete=models.PROTECT)
    file = models.FileField(upload_to='documents/')
    is_valid = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    expiration_date = models.DateField(null=True, blank=True)
    notes = models.TextField(blank=True, null=True)
    validated_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='validated_documents')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Documento'
        verbose_name_plural = 'Documentos'
        ordering = ['-created_at']
        unique_together = ('user', 'document_type')
    
    def __str__(self):
        return f"{self.user.get_full_name()} - {self.document_type.name}"


class DocumentTemplate(models.Model):
    """Templates for internal documents (contracts, offer letters, etc)."""
    
    TEMPLATE_TYPES = (
        ('offer_letter', 'Carta de Oferta'),
        ('contract', 'Contrato'),
        ('nda', 'NDA'),
        ('policy', 'Política'),
        ('checklist', 'Checklist'),
        ('other', 'Outro'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=200)
    template_type = models.CharField(max_length=20, choices=TEMPLATE_TYPES)
    content = models.TextField(help_text="Use {{variable}} for placeholders")
    version = models.PositiveIntegerField(default=1)
    is_active = models.BooleanField(default=True)
    created_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True, blank=True, related_name='created_templates')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Template de Documento'
        verbose_name_plural = 'Templates de Documento'
        ordering = ['-updated_at']
    
    def __str__(self):
        return f"{self.name} (v{self.version})"
