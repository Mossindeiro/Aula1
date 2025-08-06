from django.shortcuts import render, redirect
from app.models import Contato

# Create your views here.

def novo_contato(request):
    if request.method=='POST':
        nome = request.POST.get('nome')
        telefone = request.POST.get('telefone')
        Contato.novo(nome, telefone)
    return redirect(novo_contato)

def index(request):
    contatos = Contato.listar
    return render(request, 'index.html' , {'contatos':contatos})

def apagar_contato(request, id):
    Contato.deletar(id)
    return redirect('index')

