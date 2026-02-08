"""
URL configuration for task_manager project.

Routes:
  /admin/   -> Django admin panel
  /api/     -> DRF REST API endpoints (JSON)
  /         -> Template-based views (HTML)
"""

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('tasks.api_urls')),   # DRF API endpoints
    path('', include('tasks.urls')),            # Template-based views
]
