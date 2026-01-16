from django.urls import path
from .views import (
    lista_vagas,
    cadastro_vaga,
    desativar_vaga,
    reativar_vaga
)

urlpatterns = [
    path('', lista_vagas, name='lista_vagas'),

    path('cadastrar/', cadastro_vaga, name='cadastro_vaga'),

    path('desativar/<int:vaga_id>/', desativar_vaga, name='desativar_vaga'),
    path('reativar/<int:vaga_id>/', reativar_vaga, name='reativar_vaga'),
]
