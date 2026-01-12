"""Requests app configuration."""
from django.apps import AppConfig


class RequestsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app.requests'
    verbose_name = 'Solicitações Internas'
