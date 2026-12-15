from django.urls import path

from .views import PublicOverviewAPIView

urlpatterns = [
    path('overview/', PublicOverviewAPIView.as_view(), name='api_public_overview'),
]
