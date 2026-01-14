from rest_framework import serializers
from .models import Empresa
from telefone.serializers import TelefoneSerializer
from telefone.models import Telefone
from email_empresa.serializers import EmailEmpresaSerializer
from email_empresa.models import EmailEmpresa

class EmpresaSerializer(serializers.ModelSerializer):
    telefones = TelefoneSerializer(many=True, required=False)
    emails = EmailEmpresaSerializer(many=True, required=False)

    class Meta:
        model = Empresa
        fields = [
            "id",
            "nome",
            "cnpj",
            "descricao",
            "telefones",
            "emails",
            "created_at",
            "updated_at",
        ]

    def create(self, validated_data):
        telefones_data = validated_data.pop("telefones", [])
        emails_data = validated_data.pop("emails", [])

        empresa = Empresa.objects.create(**validated_data)

        for telefone in telefones_data:
            Telefone.objects.create(empresa=empresa, **telefone)

        for email in emails_data:
            EmailEmpresa.objects.create(empresa=empresa, **email)

        return empresa

    def update(self, instance, validated_data):
        telefones_data = validated_data.pop("telefones", None)
        emails_data = validated_data.pop("emails", None)

        instance.nome = validated_data.get("nome", instance.nome)
        instance.cnpj = validated_data.get("cnpj", instance.cnpj)
        instance.descricao = validated_data.get("descricao", instance.descricao)
        instance.save()

        if telefones_data is not None:
            instance.telefones.all().delete()
            for telefone in telefones_data:
                Telefone.objects.create(empresa=instance, **telefone)

        if emails_data is not None:
            instance.emails.all().delete()
            for email in emails_data:
                EmailEmpresa.objects.create(empresa=instance, **email)

        return instance
