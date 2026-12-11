from django.urls import path

from test_apps.django.server.views.django import django_images
from test_apps.django.server.views.drf import drf_images
from test_apps.django.server.views.ninja import ninja_api

urlpatterns = [
    path('django/', django_images, name='django_images'),
    path('drf/', drf_images, name='drf_images'),  # ty: ignore[no-matching-overload]
    path('ninja/', ninja_api.urls),
]
