from django.contrib import admin
from .models import EmailEmpresa

@admin.register(EmailEmpresa)
class EmailEmpresaAdmin(admin.ModelAdmin):
    list_display = ('email', 'tipo', 'empresa')
