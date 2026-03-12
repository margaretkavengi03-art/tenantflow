from django.urls import path
from . import views

urlpatterns = [
    path('', views.issue_list, name='issue_list'),
    path('submit/', views.issue_create, name='issue_create'),
]
