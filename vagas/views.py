from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from empresa.models import Empresa
from .models import Vaga


# ======================================================
# CADASTRAR VAGA (empresa logada)
# ======================================================
@login_required(login_url='/empresa/login/')
def cadastro_vaga(request):
    # garante que o usuário é empresa
    if not hasattr(request.user, 'empresa'):
        return redirect('/login/')

    empresa = request.user.empresa

    # bloqueia se não aprovada
    if not empresa.aprovada:
        return redirect('/empresa/dashboard/')

    if request.method == 'POST':
        titulo = request.POST.get('titulo')
        descricao = request.POST.get('descricao')
        area = request.POST.get('area')

        Vaga.objects.create(
            empresa=empresa,
            titulo=titulo,
            descricao=descricao,
            area=area,
            ativa=True
        )

        return redirect('/vagas/')

    
    return render(request, 'vagas/cadastro_vaga.html')



# ======================================================
# LISTA DE VAGAS DA EMPRESA
# ======================================================
@login_required(login_url='/empresa/login/')
def lista_vagas(request):
    empresa = request.user.empresa

    status = request.GET.get('status')  # ativa | inativa | None

    if status == 'ativas':
        vagas = Vaga.objects.filter(empresa=empresa, ativa=True)

    elif status == 'inativas':
        vagas = Vaga.objects.filter(empresa=empresa, ativa=False)

    else:
        vagas = Vaga.objects.filter(empresa=empresa)

    return render(request, 'vagas/lista_vagas.html', {
        'vagas': vagas,
        'status': status
    })


# ======================================================
# DESATIVAR VAGA
# ======================================================
@login_required(login_url='/empresa/login/')
def desativar_vaga(request, vaga_id):
    vaga = get_object_or_404(Vaga, id=vaga_id, empresa=request.user.empresa)
    vaga.ativa = False
    vaga.save()
    return redirect('/vagas/')


# ======================================================
# REATIVAR VAGA
# ======================================================
@login_required(login_url='/empresa/login/')
def reativar_vaga(request, vaga_id):
    vaga = get_object_or_404(Vaga, id=vaga_id, empresa=request.user.empresa)
    vaga.ativa = True
    vaga.save()
    return redirect('/vagas/')
