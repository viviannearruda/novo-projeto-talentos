from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login
from .models import Candidato

def cadastro_candidato(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        telefone = request.POST.get('telefone')
        curriculo = request.FILES.get('curriculo')
        participou_fap_bfd = request.POST.get('participou_fap_bfd') == 'sim'
        fap_bfd_detalhes = request.POST.get('fap_bfd_detalhes')
        area_interesse = request.POST.get('area_interesse')

        # 🔐 username seguro
        username = email.lower()

        # ✅ evita duplicidade
        if User.objects.filter(username=username).exists():
            return render(request, 'candidato/cadastro.html', {
                'erro': 'Este e-mail já está cadastrado. Faça login.'
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password='Senha1234!'  # Senha temporária, deve ser alterada posteriormente
        )

        Candidato.objects.create(
            user=user,
            nome=nome,
            email=email,
            telefone=telefone,
            curriculo=curriculo,
            participou_fap_bfd=participou_fap_bfd,
            fap_bfd_detalhes=fap_bfd_detalhes,
            area_interesse=area_interesse
        )

        login(request, user)
        return redirect('/vagas/')

    return render(request, 'candidato/cadastro.html')
