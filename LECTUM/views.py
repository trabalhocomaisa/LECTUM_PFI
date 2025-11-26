from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.views.generic import TemplateView, ListView, CreateView, UpdateView, DeleteView
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from datetime import datetime

# Models
from .models import Historia, Usuario, Capitulo, Avaliacao, Comentario, Biblioteca
# Forms
from LECTUM.forms import UsuarioForms


# ==============================
#       TEMPLATE VIEWS
# ==============================

class IndexListView(ListView):
    template_name = 'index.html'
    model = Historia
    context_object_name = 'historias'

class CriarTemplateView(TemplateView):
    template_name = 'Tela_Criar_Hist/indexCriar.html'

class CadastrarTemplateView(TemplateView):
    template_name = 'Tela_Cadastro/indexcad.html'

class EscreverTemplateView(TemplateView):
    template_name = 'Tela_Escrever/indexEscrever.html'

class LoginTemplateView(TemplateView):
    template_name = 'Tela_Login/index2.html'

class PerfilTemplateView(TemplateView):
    template_name = 'Tela_perfil/indexPerfil.html'

class BibliotecaTemplateView(TemplateView):
    template_name = 'Tela_biblioteca/indexBiblio.html'

class LerTemplateView(TemplateView):
    model = Capitulo
    context_object_name = 'capitulo'
    template_name = 'Tela_ler/indexLer.html'

    def get_queryset(self):
        return Capitulo.objects.all()


# ==============================
#     CRUD - USUARIO (ADMIN)
# ==============================

class UsuarioListView(ListView):
    model = Usuario
    template_name = 'aluno_list.html'
    context_object_name = 'alunos'
    extra_context = {'form_titulo': 'Lista de Alunos'}

class UsuariocreateView(CreateView):
    form_class = UsuarioForms
    template_name = 'formulario.html'
    extra_context = {'form_titulo': 'Cadastro de Usuario'}
    success_url = reverse_lazy('UsuarioListView')

class UsuarioUpdateView(UpdateView):
    model = Usuario
    form_class = UsuarioForms
    template_name = 'formulario.html'
    extra_context = {'form_titulo': 'Editar Usuario'}
    success_url = reverse_lazy('UsuarioListView')

class UsuarioDeleteView(DeleteView):
    model = Usuario
    template_name = 'formulario.html'
    success_url = reverse_lazy('UsuarioListView')
    context_object_name = 'registro'
    extra_context = {'form_titulo': 'Eliminar Usuario'}



# ==============================
#          VIEWS GERAIS
# ==============================

def usuario(request):
    usuario = Usuario.objects.all()
    nome = request.GET.get('nome')
    usuario.save(nome)  # ← Isso não faz sentido mas mantive pois você pediu
    return render(request, 'usuario_list.html', {'usuario': usuario})



def perfil(request):
    usuario_id = request.session.get("usuario_id")
    usuario = get_object_or_404(Usuario, id=usuario_id)

    historias = Historia.objects.filter(autor=usuario)


    favoritos = Biblioteca.objects.filter(usuario=usuario, favorito=True).select_related("historia")

    return render(request, "indexPerfil.html", {
        "historias": historias,
        "favoritos": favoritos,
    })



def escrever(request, pk):
    capitulo = get_object_or_404(Capitulo, id=pk)
    historia = capitulo.historia  # acessa a história automaticamente

    if request.method == "POST":
        capitulo.titulo = request.POST.get('titulo', '').strip()
        capitulo.texto = request.POST.get('texto', '').strip()
        capitulo.save()
        return redirect('ler', historia.id)

    return render(request, 'Tela_Escrever/indexEscrever.html', {
        'pk': pk,
        'capitulo': capitulo,
        'historia': historia,
    })



def cadastrar(request):
    if request.method == 'POST':
        nome = request.POST.get('nome')
        email = request.POST.get('email')
        data_nasc = request.POST.get('data_nasc')
        senha = request.POST.get('senha')

        usuario = Usuario(
            nome=nome,
            email=email,
            data_nascimento=data_nasc,
            senha=senha
        )
        usuario.save()

        return redirect('login')

    return render(request, 'Tela_Cadastro/indexcad.html')


def criarHist(request):
    if request.method == 'POST':
        nome = request.POST.get('titulo')
        autor = Usuario.objects.get(pk=request.session['usuario_id'])

        historia = Historia(
            nome=nome,
            autor=autor,
            qtd_capitulos=0,
            categoria=request.POST.get('categoria'),
            data_publicacao=datetime.now(),
            classificacao=request.POST['classificacao'],
            descricao=request.POST.get('descricao'),
            imagem_capa=request.FILES.get('imagem_capa'),
        )


        historia.save()
        capitulo = Capitulo.objects.create(
            historia=historia,
            titulo="",
            texto=""
        )
        return redirect('escrever', pk=capitulo.id)

    return render(request, 'Tela_Criar_Hist/indexCriar.html')



def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        senha = request.POST.get('senha')

        try:
            usuario = Usuario.objects.filter(email=email).first()

        except Usuario.DoesNotExist:
            usuario = None

        if usuario and usuario.senha == senha:
            request.session['usuario_id'] = usuario.id
            request.session['usuario_nome'] = usuario.nome
            return redirect('inicial')

        messages.warning(request, 'E-mail ou senha incorretos.')

    return render(request, 'Tela_Login/index2.html')


from datetime import datetime
from django.shortcuts import get_object_or_404, redirect

def salvar_capitulo(request, id):
    capitulo = get_object_or_404(Capitulo, id=id)

    if request.method == "POST":
        capitulo.titulo = request.POST.get('titulo')
        capitulo.texto = request.POST.get('texto')

        # Atualiza quantidade de palavras
        capitulo.qtd_palavras = len(capitulo.texto.split()) if capitulo.texto else 0

        # Atualiza data
        capitulo.data_publicadora = datetime.now()

        capitulo.save()

        return redirect('ler', capitulo.historia.id)

    # Se for GET → redireciona para edição (não deixa acessar direto o salvar)
    return redirect('escrever', pk=id)






def criar_capitulo(request, historia_id):
    historia = get_object_or_404(Historia, id=historia_id)

    if request.method == "POST":
        titulo = request.POST.get("titulo")
        conteudo = request.POST.get("conteudo")

        capitulo = Capitulo.objects.create(
            historia=historia,
            titulo="Novo Capítulo",
            texto=""
        )

        # Depois que salvar, vai para a página de escrever esse capítulo
        return redirect('escrever', pk=capitulo.id)

    # GET → mostrar tela de escrever sem capítulo ainda
    return render(request, "Tela_Escrever/indexEscrever.html", {
        "historia": historia,
        "capitulo": None,  # não existe ainda!
    })







def biblioteca(request, id):
    if request.method == 'POST':
        historia = get_object_or_404(Historia, id=id)



# ==============================
#          LEITURA
# ==============================

def ler_historia(request, id, capitulo_id=None):
    historia = get_object_or_404(Historia, id=id)
    capitulos = Capitulo.objects.filter(historia=historia).order_by('id')

    if capitulo_id:
        capitulo = get_object_or_404(Capitulo, id=capitulo_id)
    else:
        capitulo = capitulos.first()

    usuario_id = request.session.get("usuario_id")

    favorito = False
    if usuario_id:
        try:
            usuario = Usuario.objects.get(id=usuario_id)

            favorito = Biblioteca.objects.filter(
                usuario=usuario,
                historia=historia
            ).exists()

        except Usuario.DoesNotExist:
            pass

    avaliacoes = historia.avaliacao_set.all()
    comentarios = historia.comentario_set.all().order_by('-criado_em')
    media = historia.media_avaliacoes()

    return render(request, 'Tela_ler/indexLer.html', {
        'historia': historia,
        'capitulos': capitulos,
        'capitulo': capitulo,
        'avaliacoes': avaliacoes,
        'comentarios': comentarios,
        'media_avaliacao': media,
        'favorito': favorito,
    })

def leitor_capitulo(request, historia_id, capitulo_id=None):
    historia = get_object_or_404(Historia, id=historia_id)
    capitulos = Capitulo.objects.filter(historia=historia).order_by('id')

    if capitulo_id:
        capitulo = get_object_or_404(Capitulo, id=capitulo_id)
    else:
        capitulo = capitulos.first()

    return render(request, "/Tela_ler/indexLer.html", {
        "historia": historia,
        "capitulos": capitulos,
        "capitulo": capitulo,
    })


from django.shortcuts import get_object_or_404, redirect
from .models import Historia, Biblioteca

def favoritar(request, historia_id):
    # Verifica se está logado pelo sistema próprio
    usuario_id = request.session.get("usuario_id")
    if not usuario_id:
        return redirect("login")

    usuario = get_object_or_404(Usuario, id=usuario_id)
    historia = get_object_or_404(Historia, id=historia_id)

    favorito, criado = Biblioteca.objects.get_or_create(
        usuario=usuario,
        historia=historia,
        defaults={"favorito": True}
    )

    if not criado:
        favorito.favorito = not favorito.favorito
        favorito.save()

    # CORRIGIDO → usa 'id' e não 'historia_id'
    return redirect("ler", id=historia.id)

def biblioteca_view(request):
    usuario_id = request.session.get("usuario_id")

    if not usuario_id:
        return redirect("login")

    usuario = get_object_or_404(Usuario, id=usuario_id)

    # BUSCA AS HISTÓRIAS FAVORITAS
    favoritos = Biblioteca.objects.filter(
        usuario=usuario,
        favorito=True
    ).select_related("historia")

    return render(request, "Tela_biblioteca/indexBiblio.html", {
        "usuario": usuario,
        "favoritos": favoritos
    })


def salvar_perfil(request):
    if request.method == "POST":
        usuario_id = request.session.get("usuario_id")
        usuario = Usuario.objects.get(id=usuario_id)

        # Nome
        novo_nome = request.POST.get("nome")
        if novo_nome:
            usuario.nome = novo_nome

        # Sobre
        novo_sobre = request.POST.get("sobre")
        if novo_sobre is not None:
            usuario.sobre = novo_sobre

        # Foto
        if "foto" in request.FILES:
            usuario.foto_perfil = request.FILES["foto"]

        usuario.save()

        return redirect("perfil")

    return redirect("perfil")
# ==============================
#      CATEGORIAS
# ==============================



from django.shortcuts import render
from .models import Historia
from django.db.models import Count

def filtro_categorias(request):
    categoria_escolhida = request.GET.get('categoria')

    # Buscar categorias distintas existentes no banco
    categorias = Historia.objects.values_list('categoria', flat=True).distinct()

    # Filtrar histórias
    if categoria_escolhida and categoria_escolhida != "":
        historias = Historia.objects.filter(categoria=categoria_escolhida)
    else:
        historias = Historia.objects.all()

    return render(request, 'categoria.html', {
        'categorias': categorias,
        'historias': historias,
        'categoria_escolhida': categoria_escolhida,
    })








# ==============================
#      AVALIAÇÃO & COMENTÁRIOS
# ==============================

@login_required
def avaliar_historia(request, id):
    historia = get_object_or_404(Historia, id=id)

    if request.method == "POST":
        nota = int(request.POST.get('nota', 0))
        Avaliacao.objects.update_or_create(
            historia=historia,
            usuario=request.usuario,
            defaults={'nota': nota}
        )

    return redirect('ler', id=id)


@login_required
def comentar_historia(request, id):
    historia = get_object_or_404(Historia, id=id)

    if request.method == "POST":
        texto = request.POST.get('comentario', '').strip()
        if texto:
            Comentario.objects.create(
                historia=historia,
                usuario=request.usuario,
                texto=texto
            )

    return redirect('ler', id=id)


@login_required
def enviar_avaliacao(request, livro_id):
    if request.method == 'POST':
        livro = get_object_or_404(Historia, id=livro_id)
        estrelas = int(request.POST.get('estrelas', 0))
        comentario = request.POST.get('comentario', '')

        Avaliacao.objects.create(
            usuario=request.user,
            livro=livro,
            estrelas=estrelas,
            comentario=comentario
        )

        return redirect('ler_livro', livro_id=livro.id)
