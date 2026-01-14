from django.db import models

class EmailEmpresa(models.Model):
    TIPO_CHOICES = (
        ('contato', 'Contato'),
        ('financeiro', 'Financeiro'),
        ('suporte', 'Suporte'),
    )

    empresa = models.ForeignKey(
        'empresa.Empresa',
        on_delete=models.CASCADE,
        related_name='emails'
    )

    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES)
    email = models.EmailField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.email} ({self.tipo})"
