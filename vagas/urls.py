from django.urls import path
from .views import cadastro_vaga, lista_vagas

urlpatterns = [
    path('cadastrar/', cadastro_vaga, name='cadastro_vaga'),
    path('', lista_vagas, name='lista_vagas'),
]
