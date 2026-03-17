from django.shortcuts import render
from .models import Post

def inicio(request):
    return render(request, "inicio.html")

def crear_post(request):
    if request.method == "POST":
        titulo = request.POST["titulo"]
        contenido = request.POST["contenido"]
        autor = request.POST["autor"]

        post = Post(titulo=titulo, contenido=contenido, autor=autor)
        post.save()

        return render(request, "inicio.html")

    return render(request, "crear_post.html")


def buscar(request):
    return render(request, "buscar.html")


def resultados(request):
    if request.GET["titulo"]:
        titulo = request.GET["titulo"]
        posts = Post.objects.filter(titulo__icontains=titulo)
        return render(request, "resultados.html", {"posts": posts})

    return render(request, "buscar.html")
