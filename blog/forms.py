from django import forms
from .models import post, autor, categoria


class post_forma(forms.ModelForm):
    class Meta:
        model = post
        fields = ['titulo', 'contenido', 'author', 'category']


class autor_forma(forms.ModelForm):
    class Meta:
        model = autor
        fields = ['nombre', 'email']


class categoria_forma(forms.ModelForm):
    class Meta:
        model = categoria
        fields = ['nombre', 'descripcion']


class busqueda_forma(forms.Form):
    busqueda = forms.CharField(max_length=100, required=False, label='Buscar')
    autor = forms.CharField(max_length=100, required=False, label='Autor')
    categoria = forms.CharField(max_length=100, required=False, label='Categoria')
