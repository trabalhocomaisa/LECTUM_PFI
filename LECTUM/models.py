from django.db import models
from django.urls import reverse
from datetime import datetime


class Usuario(models.Model):
    nome = models.CharField(max_length=100)
    data_nascimento = models.DateField(null=True, blank=True)
    email = models.EmailField(unique=True)
    senha = models.CharField(max_length=128)
    foto_perfil = models.ImageField(upload_to='usuarios/', null=True, blank=True)


    def __str__(self):
        return self.nome


class Historia(models.Model):
    autor = models.CharField(max_length=100)
    nome = models.CharField(max_length=255)
    qtd_capitulos = models.IntegerField(default=0)
    categoria = models.CharField(max_length=100, null=True, blank=True)
    classificacao = models.CharField(max_length=50, null=True, blank=True)
    data_publicacao = models.DateField(null=True, blank=True)
    descricao = models.TextField(null=True, blank=True)
    imagem_capa = models.ImageField(upload_to='capas/', null=True, blank=True)


    def media_avaliacoes(self):
        avals = self.avaliacao_set.all()
        if avals.exists():
            return sum(a.nota for a in avals) / avals.count()
        return 0

    def __str__(self):
        return self.nome


class Avaliacao(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    historia = models.ForeignKey(Historia, on_delete=models.CASCADE)
    nome = models.CharField(max_length=100)
    comentario = models.TextField(blank=True)
    nota = models.IntegerField()
    data_avaliacao = models.DateField(auto_now_add=True)

    class Meta:
        unique_together = ('usuario', 'historia')

    def __str__(self):
        return f"{self.nome} ({self.nota}/5)"


class Capitulo(models.Model):
    titulo = models.CharField(max_length=255, blank=True, default="")
    texto = models.TextField(null=True, blank=True)
    qtd_palavras = models.IntegerField(default=0)
    data_publicadora = models.DateTimeField(auto_now=True)
    historia = models.ForeignKey(Historia, on_delete=models.CASCADE, related_name='capitulos')

    def __str__(self):
        return f'{self.titulo}'

    def get_absolute_url(self):
        return reverse("leitor_capitulo", args=[self.id])


class Biblioteca(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    historia = models.ForeignKey(Historia, on_delete=models.CASCADE)
    favorito = models.BooleanField(default=True)

    class Meta:
        unique_together = ('usuario', 'historia')

    def __str__(self):
        return f'{self.usuario.nome} - {self.historia.nome}'


class Comentario(models.Model):
    usuario = models.ForeignKey(Usuario, on_delete=models.CASCADE)
    historia = models.ForeignKey(Historia, on_delete=models.CASCADE)
    texto = models.TextField()
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.usuario.nome}: {self.texto[:30]}'
