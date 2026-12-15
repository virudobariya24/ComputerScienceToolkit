from django.urls import path

from .views import AccountMeAPIView

urlpatterns = [
    path('me/', AccountMeAPIView.as_view(), name='api_accounts_me'),
]
