from django.urls import path

from test_apps.django.server import views
from test_apps.django.server.api import api

urlpatterns = [
    path('images/', views.django_images, name='images'),
    path('api/images/', views.drf_images, name='api_images'),  # ty: ignore[no-matching-overload]
    path('ninja/', api.urls),
]
