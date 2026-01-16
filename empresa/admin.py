from django.contrib import admin
from .models import Empresa


@admin.register(Empresa)
class EmpresaAdmin(admin.ModelAdmin):
    list_display = (
        'nome',
        'cnpj',
        'associada_ecossistema',
        'aprovada'
    )

    list_filter = (
        'associada_ecossistema',
        'aprovada'
    )

    search_fields = (
        'nome',
        'cnpj'
    )

    list_editable = (
        'aprovada',
    )

    ordering = (
        'nome',
    )
