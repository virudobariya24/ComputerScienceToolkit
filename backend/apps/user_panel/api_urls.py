from django.urls import path

from .views import UserPanelProfileAPIView

urlpatterns = [
    path('me/', UserPanelProfileAPIView.as_view(), name='api_user_panel_me'),
]
