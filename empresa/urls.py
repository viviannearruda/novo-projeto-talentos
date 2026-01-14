from django.urls import path
from .views import cadastro_empresa, dashboard_empresa

urlpatterns = [
    path('cadastro/', cadastro_empresa, name='cadastro_empresa'),
    path('dashboard/', dashboard_empresa, name='dashboard_empresa'),
]
