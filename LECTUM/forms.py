from django import forms
from LECTUM.models import Usuario, Biblioteca, Avaliacao, Capitulo, Historia

class UsuarioForms(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = '__all__'



class BibliotecaForm(forms.ModelForm):
    class Meta:
        model = Biblioteca
        fields = '__all__'
        #exclude = ('usuario',)
        #labels = {
        #    'nome': 'Nome',
        #}
        widgets = {
            'nome': forms.TextInput(attrs={'class': 'form-control'}),
        }