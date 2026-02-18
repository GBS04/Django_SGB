from django.contrib import admin
from .models import post, autor, categoria


@admin.register(post)
class post_admin(admin.ModelAdmin):
    list_display = ('titulo', 'author', 'category', 'fecha_publicacion')


@admin.register(autor)
class autor_admin(admin.ModelAdmin):
    list_display = ('nombre', 'email')


@admin.register(categoria)
class categoria_admin(admin.ModelAdmin):
    list_display = ('nombre',)
