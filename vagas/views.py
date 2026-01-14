from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Vaga


@login_required
def cadastro_vaga(request):
    sucesso = None

    # empresa vinculada ao usuário logado
    empresa = request.user.empresa

    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descricao = request.POST.get('descricao')
        area = request.POST.get('area')

        Vaga.objects.create(
            titulo=titulo,
            descricao=descricao,
            area=area,
            empresa=empresa
        )

        sucesso = "Vaga cadastrada com sucesso!"

    return render(
        request,
        'vagas/cadastro_vaga.html',
        {
            'sucesso': sucesso
        }
    )
@login_required
def lista_vagas(request):
    empresa = request.user.empresa
    vagas = Vaga.objects.filter(empresa=empresa, ativa=True)

    return render(
        request,
        'vagas/lista_vagas.html',
        {'vagas': vagas}
    )
