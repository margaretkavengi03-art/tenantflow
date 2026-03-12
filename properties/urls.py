from django.urls import path
from . import views

urlpatterns = [
    path('', views.property_list, name='property_list'),
    path('add/', views.property_create, name='property_create'),
    path('units/', views.unit_list, name='unit_list'),
    path('units/add/', views.unit_create, name='unit_create'),
    path('tenants/', views.tenant_list, name='tenant_list'),
    path('tenants/assign/<int:tenant_id>/', views.tenant_assign, name='tenant_assign'),
]
