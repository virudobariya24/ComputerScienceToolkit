from django.urls import path

from . import views

app_name = 'web_admin'

urlpatterns = [
    path('', views.web_admin_dashboard_view, name='dashboard'),
]
