"""URL configuration for requests app."""
from django.urls import path
from . import views

app_name = 'requests'

urlpatterns = [
    path('', views.request_list, name='request_list'),
    path('create/', views.request_create, name='request_create'),
    path('<uuid:pk>/', views.request_detail, name='request_detail'),
    path('<uuid:pk>/approve/', views.request_approve, name='request_approve'),
    path('<uuid:pk>/reject/', views.request_reject, name='request_reject'),
]
