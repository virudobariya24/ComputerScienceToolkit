from django.urls import path

from .views import WebAdminSummaryAPIView

urlpatterns = [
    path('summary/', WebAdminSummaryAPIView.as_view(), name='api_web_admin_summary'),
]
