"""URL configuration for onboarding app."""
from django.urls import path
from . import views

app_name = 'onboarding'

urlpatterns = [
    path('', views.onboarding_list, name='onboarding_list'),
    path('<uuid:pk>/', views.onboarding_detail, name='onboarding_detail'),
    path('checklist-item/<uuid:pk>/toggle/', views.checklist_item_toggle, name='checklist_item_toggle'),
]
