from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views


urlpatterns = [
    path('admin/', admin.site.urls),

    # APIs
    path('api/empresa/', include('empresa.api_urls')),
    path('api/candidato/', include('candidato.api_urls')),

    # Frontend
    path('empresa/', include('empresa.urls')),
    path('candidato/', include('candidato.urls')),
    path('vagas/', include('vagas.urls')),

   
]


