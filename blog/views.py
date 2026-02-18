from django.shortcuts import render, redirect
from .models import post, autor, categoria
from .forms import post_forma, autor_forma, categoria_forma, busqueda_forma
from django.db.models import Q


def post_list(request):
    posts = post.objects.all()
    busqueda_form = busqueda_forma(request.GET or None)
    busqueda = request.GET.get('busqueda')
    autor_q = request.GET.get('autor')
    categoria_q = request.GET.get('categoria')

    if busqueda:
        posts = posts.filter(
            Q(titulo__icontains=busqueda)
            | Q(contenido__icontains=busqueda)
            | Q(author__nombre__icontains=busqueda)
            | Q(category__nombre__icontains=busqueda)
        )
    if autor_q:
        posts = posts.filter(author__nombre__icontains=autor_q)
    if categoria_q:
        posts = posts.filter(category__nombre__icontains=categoria_q)
    return render(request, 'blog/post_list.html', context={"posts": posts, 'busqueda_forma': busqueda_form})


def post_detalle(request, pk):
    try:
        objeto = post.objects.get(pk=pk)
    except post.DoesNotExist:
        objeto = None
    return render(request, 'blog/post_detail.html', {'post': objeto})


def crear_post(request):
    if request.method == 'POST':
        form = post_forma(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog:post_list')
    else:
        form = post_forma()
    return render(request, 'blog/post_form.html', {'form': form, 'title': 'Crear Post'})


def crear_autor(request):
    if request.method == 'POST':
        form = autor_forma(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog:post_list')
    else:
        form = autor_forma()
    return render(request, 'blog/author_form.html', {'form': form, 'title': 'Crear Autor'})


def crear_categoria(request):
    if request.method == 'POST':
        form = categoria_forma(request.POST)
        if form.is_valid():
            form.save()
            return redirect('blog:post_list')
    else:
        form = categoria_forma()
    return render(request, 'blog/category_form.html', {'form': form, 'title': 'Crear Categoria'})