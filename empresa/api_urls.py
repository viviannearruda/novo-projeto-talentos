from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import EmpresaViewSet, cadastro_empresa

router = DefaultRouter()
router.register(r"empresas", EmpresaViewSet, basename="empresa")

urlpatterns = [
    path("cadastro/", cadastro_empresa, name="cadastro_empresa"),
    path("", include(router.urls)),
]
