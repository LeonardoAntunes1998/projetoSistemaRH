"""URL configuration for auditing app."""
from django.urls import path
from . import views

app_name = 'auditing'

urlpatterns = [
    path('logs/', views.audit_log_list, name='audit_log_list'),
]
