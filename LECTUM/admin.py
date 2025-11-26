from django.contrib import admin

from LECTUM.models import Usuario, Historia, Avaliacao, Capitulo, Biblioteca


# Register your models here.
@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ['nome', 'data_nascimento', 'email', 'senha', 'foto_perfil']

@admin.register(Historia)
class HistoriaAdmin(admin.ModelAdmin):
    list_display = ['nome', 'autor', 'qtd_capitulos', 'categoria', 'classificacao', 'data_publicacao', 'descricao', 'imagem_capa']

@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = ['nome', 'comentario', 'nota', 'data_avaliacao']

@admin.register(Capitulo)
class CapituloAdmin(admin.ModelAdmin):
    list_display = ['titulo','qtd_palavras', 'data_publicadora']

@admin.register(Biblioteca)
class BibliotecaAdmin(admin.ModelAdmin):
    list_display = ['usuario', 'historia', 'favorito']