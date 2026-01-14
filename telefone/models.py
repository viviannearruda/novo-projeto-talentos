from django.db import models
from empresa.models import Empresa

class Telefone(models.Model):

    TIPO_CHOICES = (
        ('celular', 'Celular'),
        ('fixo', 'Fixo'),
    )

    empresa = models.ForeignKey(
        Empresa,
        on_delete=models.CASCADE,
        related_name='telefones'
    )

    tipo = models.CharField(
        max_length=20,
        choices=TIPO_CHOICES
    )

    ddd = models.CharField(
        max_length=3
    )

    numero = models.CharField(
        max_length=15
    )

    def __str__(self):
        return f"({self.ddd}) {self.numero} - {self.tipo}"
