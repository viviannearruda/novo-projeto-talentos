from django.contrib import admin
from .models import Telefone

@admin.register(Telefone)
class TelefoneAdmin(admin.ModelAdmin):
    list_display = ("empresa", "tipo", "ddd", "numero")
    list_filter = ("tipo",)
    search_fields = ("numero",)
