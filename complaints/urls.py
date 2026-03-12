from django.urls import path
from . import views

urlpatterns = [
    path('tenant/', views.tenant_complaint_list, name='tenant_complaint_list'),
    path('tenant/submit/', views.tenant_complaint_create, name='tenant_complaint_create'),
    path('landlord/', views.landlord_complaint_list, name='landlord_complaint_list'),
    path('landlord/<int:complaint_id>/', views.landlord_complaint_detail, name='landlord_complaint_detail'),
]
