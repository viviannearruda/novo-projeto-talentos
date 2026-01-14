from django.contrib import admin
from .models import Vaga

@admin.register(Vaga)
class VagaAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'empresa', 'area', 'ativa')
    list_filter = ('area', 'ativa')
    search_fields = ('titulo', 'empresa__nome')
