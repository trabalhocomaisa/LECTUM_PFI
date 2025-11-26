"""
URL configuration for DjangoProject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.contrib.auth.views import LogoutView

from LECTUM import views
from LECTUM.views import *
from django.urls import path
from django.conf import settings
from django.contrib.auth import views as auth_views
from django.conf.urls.static import static
from django.views.generic import RedirectView
from django.urls import path





urlpatterns = [
    path('admin/', admin.site.urls),
    path('', RedirectView.as_view(pattern_name='cadastrar', permanent=False)),

    # Criação de História
    path('criar/', criarHist, name='criar'),

    # Cadastro e Login
    path('cadastrar/', cadastrar, name='cadastrar'),
    path('login/', login_view, name='login'),

    # Página para escrever capítulo
    path('escrever/<int:pk>/', views.escrever, name='escrever'),

    # Salvar (se realmente precisar)

path('salvar/<int:id>/', salvar_capitulo, name='salvar'),

    # Outras páginas
    path('inicial/', IndexListView.as_view(), name='inicial'),
    path('perfil/', PerfilTemplateView.as_view(), name='perfil'),


    # Leitura
    path("leitor/<int:historia_id>/", leitor_capitulo, name="leitor"),
    path("leitor/<int:historia_id>/<int:capitulo_id>/", leitor_capitulo, name="leitor_capitulo"),
    path('ler/<int:id>/', views.ler_historia, name='ler'),
    path('ler/<int:id>/<int:capitulo_id>/', views.ler_historia, name='ler_capitulo'),

    # Avaliação
    path('avaliar/<int:id>/', views.avaliar_historia, name='avaliar'),
    path('comentar/<int:id>/', views.comentar_historia, name='comentar'),

path('historia/<int:historia_id>/criar-capitulo/', views.criar_capitulo, name='criar_capitulo'),
path("favoritar/<int:historia_id>/", views.favoritar, name="favoritar"),
path("biblioteca/", views.biblioteca_view, name="biblioteca"),

path('categorias/', views.filtro_categorias, name='filtro_categorias'),



# urls.py
path('perfil/salvar/', views.salvar_perfil, name='salvar_perfil'),



    # Criar novo capítulo

]




if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
