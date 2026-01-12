"""URL configuration for contracts app."""
from django.urls import path
from . import views

app_name = 'contracts'

urlpatterns = [
    path('', views.contract_list, name='contract_list'),
    path('<uuid:pk>/', views.contract_detail, name='contract_detail'),
    path('<uuid:contract_pk>/occurrence/register/', views.occurrence_register, name='occurrence_register'),
]
