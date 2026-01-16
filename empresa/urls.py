from django.urls import path
from .views import login_empresa, dashboard_empresa, cadastro_empresa, logout_empresa, editar_empresa

urlpatterns = [
    path('login/', login_empresa, name='login_empresa'),
    path('dashboard/', dashboard_empresa, name='dashboard_empresa'),
    path('cadastro/', cadastro_empresa, name='cadastro_empresa'),
    path('logout/', logout_empresa, name='logout_empresa'),
    path('editar/', editar_empresa, name='editar_empresa'),
]
