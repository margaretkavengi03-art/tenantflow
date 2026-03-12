from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('users/', include('users.urls')),
    path('properties/', include('properties.urls')),
    path('complaints/', include('complaints.urls')),
    path('issues/', include('issues.urls')),
]
