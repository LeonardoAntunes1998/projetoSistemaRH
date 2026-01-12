"""URL configuration for recruitment app."""
from django.urls import path
from . import views

app_name = 'recruitment'

urlpatterns = [
    # Jobs
    path('jobs/', views.job_list, name='job_list'),
    path('jobs/create/', views.job_create, name='job_create'),
    path('jobs/<uuid:pk>/', views.job_detail, name='job_detail'),
    
    # Candidates
    path('candidates/', views.candidate_list, name='candidate_list'),
    path('candidates/<uuid:pk>/', views.candidate_detail, name='candidate_detail'),
    
    # Applications
    path('applications/<uuid:pk>/', views.application_detail, name='application_detail'),
    path('applications/<uuid:pk>/status/', views.application_status_change, name='application_status_change'),
]
