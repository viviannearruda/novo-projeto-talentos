from django.db import models
from django.contrib.auth.models import User


class Empresa(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='empresa'
    )

    nome = models.CharField(max_length=150)
    cnpj = models.CharField(max_length=18, unique=True)
    descricao = models.TextField()

    associada_ecossistema = models.BooleanField(default=False)

    # ✅ NOVO CAMPO
    aprovada = models.BooleanField(default=False)

    def __str__(self):
        return self.nome
