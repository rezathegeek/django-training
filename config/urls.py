"""
Main URL configuration for the Django E-Commerce project.

All app-specific URLs are included here using include().
In development, Django also serves uploaded media files.
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # Django admin
    path("admin/", admin.site.urls),

    # API routes — each app manages its own url patterns
    path("api/products/", include("apps.products.urls", namespace="products")),
    path("api/categories/", include("apps.categories.urls", namespace="categories")),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

