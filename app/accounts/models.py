"""Models for user accounts and authentication."""
from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.core.validators import EmailValidator
import uuid


class User(AbstractUser):
    """Custom User model with additional fields."""
    
    ROLE_CHOICES = (
        ('admin', 'Administrador do Sistema'),
        ('rh_manager', 'RH (Gestor)'),
        ('rh_analyst', 'RH (Analista)'),
        ('contract_officer', 'Fiscal de Contrato'),
        ('employee', 'Colaborador'),
        ('candidate', 'Candidato'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='candidate')
    phone = models.CharField(max_length=20, blank=True, null=True)
    document_number = models.CharField(max_length=20, unique=True, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.get_full_name()} ({self.get_role_display()})"
    
    def has_perm(self, perm, obj=None):
        """Check if user has permission based on role."""
        if self.is_superuser:
            return True
        return super().has_perm(perm, obj)


class Profile(models.Model):
    """User profile extending User model - stores role-specific data."""
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    department = models.ForeignKey('org.Department', on_delete=models.SET_NULL, null=True, blank=True)
    manager = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='subordinates')
    birth_date = models.DateField(blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    state = models.CharField(max_length=2, blank=True, null=True)
    zip_code = models.CharField(max_length=10, blank=True, null=True)
    bank_account = models.CharField(max_length=100, blank=True, null=True)
    notes = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Perfil'
        verbose_name_plural = 'Perfis'
    
    def __str__(self):
        return f"Perfil: {self.user.get_full_name()}"


class Permission(models.Model):
    """Custom permission model mapped to roles."""
    
    PERMISSION_CATEGORIES = (
        ('users', 'Gestão de Usuários'),
        ('org', 'Gestão Organizacional'),
        ('recruitment', 'Recrutamento'),
        ('onboarding', 'Onboarding'),
        ('documents', 'Documentos'),
        ('requests', 'Solicitações'),
        ('contracts', 'Contratos'),
        ('auditing', 'Auditoria'),
    )
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=20, choices=PERMISSION_CATEGORIES)
    code = models.CharField(max_length=50, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Permissão'
        verbose_name_plural = 'Permissões'
    
    def __str__(self):
        return self.name


class RolePermission(models.Model):
    """Mapping between roles and permissions (RBAC)."""
    
    ROLE_CHOICES = User.ROLE_CHOICES
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    permission = models.ForeignKey(Permission, on_delete=models.CASCADE, related_name='roles')
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = 'Permissão por Papel'
        verbose_name_plural = 'Permissões por Papel'
        unique_together = ('role', 'permission')
    
    def __str__(self):
        return f"{self.get_role_display()} - {self.permission.name}"
