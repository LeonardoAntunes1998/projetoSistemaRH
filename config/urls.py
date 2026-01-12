"""Main URL Configuration for DSS-RH System."""
from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path, include

urlpatterns = [
    path('', include('app.core.urls')),
    path('admin/', admin.site.urls),
    
    # Local app URLs
    path('accounts/', include('app.accounts.urls')),
    path('org/', include('app.org.urls')),
    path('recruitment/', include('app.recruitment.urls')),
    path('onboarding/', include('app.onboarding.urls')),
    path('documents/', include('app.documents.urls')),
    path('requests/', include('app.requests.urls')),
    path('contracts/', include('app.contracts.urls')),
    path('auditing/', include('app.auditing.urls')),
    path('integrations/', include('app.integrations.urls')),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
