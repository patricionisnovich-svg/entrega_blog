from django.shortcuts import get_object_or_404, render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PostForm
from .models import Post
from django.db.models import Q

def inicio(request):
    return render(request, 'posts/inicio.html')

def acercade(request):
    return render(request, 'posts/acerca.html')

def lista_posts(request):
    busqueda = request.GET.get('q')
    posts = Post.objects.filter(ESTADO="Publicado").order_by('-fecha_creacion')
    if busqueda:
        posts = posts.filter(Q(titulo__icontains=busqueda) | Q(contenido__icontains=busqueda))
    return render(request, 'posts/lista_posts.html', {
        'posts': posts,
        'busqueda': busqueda,
    })

@login_required
def crear_post(request):
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, "Post creado con éxito.")
            return redirect("lista_posts")
    else:
        form = PostForm()
    return render(request, "posts/post_form.html", {
        "form": form,
        "titulo_pagina": "Crear post",
        "texto_boton": "Crear"
    })

def detalle_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, "posts/detalle_post.html", {
        "post": post
    })

@login_required
def editar_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Post actualizado con éxito.")
            return redirect("detalle_post", slug=post.slug)
    else:
        form = PostForm(instance=post)
    return render(request, "posts/post_form.html", {
        "form": form,
        "post": post,
        "titulo_pagina": "Editar post",
        "texto_boton": "Guardar cambios"
    })

@login_required
def eliminar_post(request, slug):
    post = get_object_or_404(Post, slug=slug)
    if request.method == "POST":
        post.delete()
        messages.success(request, "Post eliminado con éxito.")
        return redirect("lista_posts")
    return render(request, "posts/post_confirm_delete.html", {
        "post": post
    })