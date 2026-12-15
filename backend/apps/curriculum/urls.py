from django.urls import path

from . import views

app_name = 'curriculum'

urlpatterns = [
    path('', views.curriculum_list_view, name='list'),
]
