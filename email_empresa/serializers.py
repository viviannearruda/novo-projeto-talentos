from rest_framework import serializers
from .models import EmailEmpresa

class EmailEmpresaSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmailEmpresa
        fields = ['id', 'tipo', 'email']
