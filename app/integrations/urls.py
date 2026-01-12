"""URL configuration for integrations app."""
from django.urls import path
from . import views

app_name = 'integrations'

urlpatterns = [
    path('', views.integration_list, name='integration_list'),
    path('webhooks/', views.webhook_log_list, name='webhook_log_list'),
]
