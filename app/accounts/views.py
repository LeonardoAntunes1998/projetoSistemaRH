"""Views for accounts module."""
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse
from .models import User, Profile
import logging

logger = logging.getLogger(__name__)


def login_view(request):
    """User login view."""
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            logger.info(f"User {username} logged in")
            return redirect('core:dashboard')
        else:
            return render(request, 'accounts/login.html', {
                'error': 'Usuário ou senha inválidos'
            })
    return render(request, 'accounts/login.html')


def logout_view(request):
    """User logout view."""
    username = request.user.username
    logout(request)
    logger.info(f"User {username} logged out")
    return redirect('accounts:login')


@login_required
def profile_view(request):
    """User profile view."""
    try:
        profile = request.user.profile
    except Profile.DoesNotExist:
        profile = None
    
    return render(request, 'accounts/profile.html', {
        'profile': profile,
        'user': request.user
    })


@login_required
@require_http_methods(["GET", "POST"])
def profile_edit(request):
    """Edit user profile."""
    try:
        profile = request.user.profile
    except Profile.DoesNotExist:
        profile = Profile.objects.create(user=request.user)
    
    if request.method == 'POST':
        request.user.first_name = request.POST.get('first_name', request.user.first_name)
        request.user.last_name = request.POST.get('last_name', request.user.last_name)
        request.user.phone = request.POST.get('phone', '')
        request.user.save()
        
        profile.birth_date = request.POST.get('birth_date') or None
        profile.address = request.POST.get('address', '')
        profile.city = request.POST.get('city', '')
        profile.state = request.POST.get('state', '')
        profile.zip_code = request.POST.get('zip_code', '')
        profile.save()
        
        return redirect('accounts:profile')
    
    return render(request, 'accounts/profile_edit.html', {
        'profile': profile,
        'user': request.user
    })
