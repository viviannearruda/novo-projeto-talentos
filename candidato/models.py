from django.db import models

class Candidato(models.Model):
    AREA_INTERESSE_CHOICES = [
        ('frontend', 'Frontend'),
        ('backend', 'Backend'),
        ('fullstack', 'Fullstack'),
        ('mobile', 'Mobile'),
        ('dados', 'Dados'),
        ('ia', 'Inteligência Artificial'),
        ('outros', 'Outros'),
    ]

    nome = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefone = models.CharField(max_length=20)

    curriculo = models.FileField(
        upload_to='curriculos/',
        blank=True,
        null=True
    )

    participou_fap_bfd = models.BooleanField(default=False)
    fap_bfd_detalhes = models.TextField(
        blank=True,
        null=True,
        help_text="Ano e área (se participou do FAP ou BFD)"
    
    )


    area_interesse = models.CharField(
        max_length=20,
        choices=AREA_INTERESSE_CHOICES
    )

    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
