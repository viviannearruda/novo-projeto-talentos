from rest_framework import viewsets
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import Empresa
from .serializers import EmpresaSerializer
from telefone.models import Telefone
from email_empresa.models import EmailEmpresa


# ======================================================
# LOGIN DA EMPRESA
# ======================================================
def login_empresa(request):
    erro = None

    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('password')

        user = authenticate(
            request,
            username=email,
            password=senha
        )

        if user is not None:
            if hasattr(user, 'empresa'):
                empresa = user.empresa

                if not empresa.aprovada:
                    erro = 'Cadastro ainda não aprovado pelo administrador.'
                else:
                    login(request, user)
                    return redirect('/empresa/dashboard/')
            else:
                erro = 'Este usuário não pertence a uma empresa.'
        else:
            erro = 'Email ou senha inválidos.'

    return render(request, 'empresa/login_empresa.html', {
        'erro': erro
    })


# ======================================================
# LOGOUT
# ======================================================
@login_required
def logout_empresa(request):
    logout(request)
    return redirect('/empresa/login/')


# ======================================================
# DASHBOARD DA EMPRESA
# ======================================================
@login_required(login_url='/empresa/login/')
def dashboard_empresa(request):
    if not hasattr(request.user, 'empresa'):
        return redirect('/empresa/login/')

    empresa = request.user.empresa

    return render(
        request,
        'empresa/dashboard.html',
        {
            'empresa': empresa,
            'aguardando_aprovacao': not empresa.aprovada
        }
    )


# ======================================================
# EDITAR DADOS DA EMPRESA
# ======================================================
@login_required(login_url='/empresa/login/')
def editar_empresa(request):
    empresa = request.user.empresa

    if not empresa.aprovada:
        return redirect('/empresa/dashboard/')

    telefones = empresa.telefones.all()
    emails = empresa.emails.all()

    if request.method == 'POST':
        empresa.nome = request.POST.get('nome')
        empresa.descricao = request.POST.get('descricao')
        empresa.save()

        # REMOVER TELEFONES
        remover_telefones = request.POST.getlist('remover_telefone[]')
        Telefone.objects.filter(id__in=remover_telefones).delete()

        # ATUALIZAR TELEFONES
        for telefone_id, tipo, ddd, numero in zip(
            request.POST.getlist('telefone_id[]'),
            request.POST.getlist('tipo[]'),
            request.POST.getlist('ddd[]'),
            request.POST.getlist('numero[]')
        ):
            Telefone.objects.filter(id=telefone_id).update(
                tipo=tipo,
                ddd=ddd,
                numero=numero
            )

        # REMOVER EMAILS
        remover_emails = request.POST.getlist('remover_email[]')
        EmailEmpresa.objects.filter(id__in=remover_emails).delete()

        # ATUALIZAR EMAILS
        for email_id, tipo, email in zip(
            request.POST.getlist('email_id[]'),
            request.POST.getlist('tipo_email[]'),
            request.POST.getlist('email[]')
        ):
            EmailEmpresa.objects.filter(id=email_id).update(
                tipo=tipo,
                email=email
            )

        return redirect('/empresa/dashboard/')

    return render(request, 'empresa/editar_empresa.html', {
        'empresa': empresa,
        'telefones': telefones,
        'emails': emails
    })


# ======================================================
# API - EMPRESA
# ======================================================
class EmpresaViewSet(viewsets.ModelViewSet):
    queryset = Empresa.objects.all().order_by("nome")
    serializer_class = EmpresaSerializer


# ======================================================
# CADASTRO DE EMPRESA (AGUARDA APROVAÇÃO)
# ======================================================
def cadastro_empresa(request):
    erro = None
    sucesso = None

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        nome = request.POST.get('nome')
        cnpj = request.POST.get('cnpj')
        descricao = request.POST.get('descricao')
        associada = request.POST.get('associada')

        tipos = request.POST.getlist('tipo[]')
        ddds = request.POST.getlist('ddd[]')
        numeros = request.POST.getlist('numero[]')

        tipos_email = request.POST.getlist('tipo_email[]')
        emails = request.POST.getlist('email[]')

        if not associada:
            erro = 'Somente empresas associadas ao ecossistema da Aponti podem se cadastrar.'
        elif password != password2:
            erro = 'As senhas não coincidem.'
        elif Empresa.objects.filter(cnpj=cnpj).exists():
            erro = 'Já existe uma empresa cadastrada com este CNPJ.'
        elif User.objects.filter(username=email).exists():
            erro = 'Este email já está cadastrado.'
        else:
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password
            )

            empresa = Empresa.objects.create(
                user=user,
                nome=nome,
                cnpj=cnpj,
                descricao=descricao,
                associada_ecossistema=True,
                aprovada=False  # ⏳ aguardando admin
            )

            for tipo, ddd, numero in zip(tipos, ddds, numeros):
                Telefone.objects.create(
                    empresa=empresa,
                    tipo=tipo,
                    ddd=ddd,
                    numero=numero
                )

            for tipo, email_empresa in zip(tipos_email, emails):
                EmailEmpresa.objects.create(
                    empresa=empresa,
                    tipo=tipo,
                    email=email_empresa
                )

            sucesso = 'Cadastro realizado com sucesso! Aguarde aprovação do administrador.'

    return render(request, 'empresa/cadastro_empresa.html', {
        'erro': erro,
        'sucesso': sucesso
    })


# ======================================================
# TROCAR SENHA DA EMPRESA
# ======================================================
@login_required(login_url='/empresa/login/')
def trocar_senha_empresa(request):
    erro = None
    sucesso = None

    if request.method == 'POST':
        senha_atual = request.POST.get('senha_atual')
        nova_senha = request.POST.get('nova_senha')
        confirmar = request.POST.get('confirmar')

        if not request.user.check_password(senha_atual):
            erro = 'Senha atual incorreta.'
        elif nova_senha != confirmar:
            erro = 'As senhas não coincidem.'
        else:
            request.user.set_password(nova_senha)
            request.user.save()
            login(request, request.user)
            sucesso = 'Senha alterada com sucesso.'

    return render(request, 'empresa/trocar_senha.html', {
        'erro': erro,
        'sucesso': sucesso
    })
