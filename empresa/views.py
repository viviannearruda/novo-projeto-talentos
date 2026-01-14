from rest_framework import viewsets
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .models import Empresa
from .serializers import EmpresaSerializer
from telefone.models import Telefone
from email_empresa.models import EmailEmpresa


# ================= DASHBOARD =================
@login_required(login_url='/login/')
def dashboard_empresa(request):
    if not hasattr(request.user, 'empresa'):
        return redirect('/login/')

    empresa = request.user.empresa
    return render(request, 'empresa/dashboard.html', {'empresa': empresa})



# ================= API =================
class EmpresaViewSet(viewsets.ModelViewSet):
    queryset = Empresa.objects.all().order_by("nome")
    serializer_class = EmpresaSerializer


# ================= CADASTRO =================
def cadastro_empresa(request):
    erro = None
    sucesso = None

    if request.method == 'POST':
        # ---------- acesso ----------
        email = request.POST.get('email')
        password = request.POST.get('password')
        password2 = request.POST.get('password2')

        # ---------- dados da empresa ----------
        nome = request.POST.get('nome')
        cnpj = request.POST.get('cnpj')
        descricao = request.POST.get('descricao')
        associada = request.POST.get('associada')

        # ---------- telefones ----------
        tipos = request.POST.getlist('tipo[]')
        ddds = request.POST.getlist('ddd[]')
        numeros = request.POST.getlist('numero[]')

        # ---------- emails de contato ----------
        tipos_email = request.POST.getlist('tipo_email[]')
        emails = request.POST.getlist('email[]')

        # ================= VALIDAÇÕES =================

        # regra de negócio
        if not associada:
            erro = 'Somente empresas associadas ao ecossistema da Aponti podem se cadastrar.'

        # senha
        elif password != password2:
            erro = 'As senhas não coincidem.'

        # cnpj duplicado
        elif Empresa.objects.filter(cnpj=cnpj).exists():
            erro = 'Já existe uma empresa cadastrada com este CNPJ.'

        # usuário duplicado
        elif User.objects.filter(username=email).exists():
            erro = 'Este email já está cadastrado.'

        # ================= CRIAÇÃO =================
        else:
            # 🔐 cria usuário da empresa
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password
            )

            # 🏢 cria empresa vinculada
            empresa = Empresa.objects.create(
                user=user,
                nome=nome,
                cnpj=cnpj,
                descricao=descricao,
                associada_ecossistema=True
            )

            # 📞 Telefones
            for tipo, ddd, numero in zip(tipos, ddds, numeros):
                Telefone.objects.create(
                    empresa=empresa,
                    tipo=tipo,
                    ddd=ddd,
                    numero=numero
                )

            # 📧 E-mails de contato
            for tipo, email_empresa in zip(tipos_email, emails):
                EmailEmpresa.objects.create(
                    empresa=empresa,
                    tipo=tipo,
                    email=email_empresa
                )

            # 🔐 login automático
            login(request, user)

            return redirect('/empresa/dashboard/')

    return render(request, 'empresa/cadastro_empresa.html', {
        'erro': erro,
        'sucesso': sucesso
    })
