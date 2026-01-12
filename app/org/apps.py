"""Org app configuration."""
from django.apps import AppConfig


class OrgConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'app.org'
    verbose_name = 'Estrutura Organizacional'
