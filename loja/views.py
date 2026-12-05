from django.shortcuts import render
from .models import Produto

def inicio(request):
    produtos = Produto.objects.all()
    return render(request, 'loja/inicio.html', {'produtos': produtos})
    