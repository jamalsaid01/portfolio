from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from core.admin_views import dashboard


urlpatterns = [
    # Django Admin
    path("admin/", admin.site.urls),

    # Custom Admin Dashboard
    path("admin/dashboard/", dashboard, name="admin-dashboard"),

    # Main App
    path("", include("core.urls")),
]

# ---------------------------------------------------
# MEDIA FILES (Development Only)
# Used for uploaded files like project images
# ---------------------------------------------------
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )