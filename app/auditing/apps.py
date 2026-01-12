"""Auditing app configuration."""
from django.apps import AppConfig


class AuditingConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app.auditing'
    verbose_name = 'Auditoria'
    
    def ready(self):
        import app.auditing.signals
