from django.db import models
from empresa.models import Empresa

class Vaga(models.Model):
    TIPO_CHOICES = (
        ('frontend', 'Front-end'),
        ('backend', 'Back-end'),
        ('fullstack', 'Full Stack'),
        ('dados', 'Dados'),
        ('devops', 'DevOps'),
        ('mobile', 'Mobile'),
    )

    empresa = models.ForeignKey(
        Empresa,
        on_delete=models.CASCADE,
        related_name='vagas'
    )

    titulo = models.CharField(max_length=150)
    descricao = models.TextField()
    area = models.CharField(max_length=20, choices=TIPO_CHOICES)

    ativa = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} - {self.empresa.nome}"
