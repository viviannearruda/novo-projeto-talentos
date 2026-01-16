from django.contrib import admin
from django.urls import path, include
from django.shortcuts import render


def login_publico(request):
    return render(request, 'login_publico.html')


urlpatterns = [
    path('', login_publico, name='login_publico'),

    path('admin/', admin.site.urls),

    path('empresa/', include('empresa.urls')),
    path('candidato/', include('candidato.urls')),
    path('vagas/', include('vagas.urls')),

    path('api/empresa/', include('empresa.api_urls')),
    path('api/candidato/', include('candidato.api_urls')),
]
