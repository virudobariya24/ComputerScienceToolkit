from django.urls import path

from . import views

app_name = 'user_panel'

urlpatterns = [
    path('', views.panel_dashboard_view, name='dashboard'),
]
