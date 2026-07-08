from django.contrib import admin
from django.urls import path
from django.shortcuts import render

def login_view(request):
    return render(request, 'login.html')

def registro_view(request):
    return render(request, 'registro.html')

urlpatterns = [
    path('', login_view, name='login'),
    path('registro/', registro_view, name='registro'),
    path('admin/', admin.site.urls),
]
