"""URL configuration for org app."""
from django.urls import path
from . import views

app_name = 'org'

urlpatterns = [
    path('', views.org_dashboard, name='org_dashboard'),
    path('departments/', views.department_list, name='department_list'),
    path('units/', views.unit_list, name='unit_list'),
]
