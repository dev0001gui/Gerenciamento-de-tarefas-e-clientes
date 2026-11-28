
from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarefa, Cliente
from .forms import TarefaForm, ClienteForm


def lista_tarefas(request):
    tarefas = Tarefa.objects.all()

    return render(request, 'tarefas/lista_tarefas.html', {
        'tarefas': tarefas
    })


def nova_tarefa(request):
    if request.method == 'POST':
        formulario = TarefaForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_tarefas')
    else:
        formulario = TarefaForm()

    return render(request, 'tarefas/nova_tarefa.html', {
        'formulario': formulario
    })

def editar_tarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id)

    if request.method == 'POST':
        formulario = TarefaForm(request.POST, instance=tarefa)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_tarefas')
    else:
        formulario = TarefaForm(instance=tarefa)

    return render(request, 'tarefas/editar_tarefa.html', {
        'formulario': formulario
    })

def excluir_tarefa(request, id):
    tarefa = get_object_or_404(Tarefa, id=id)

    if request.method == 'POST':
        tarefa.delete()
        return redirect('lista_tarefas')

    return render(request, 'tarefas/excluir_tarefa.html', {
        'tarefa': tarefa
    })

def lista_clientes(request):
    clientes = Cliente.objects.all().order_by('nome')

    return render(request, 'tarefas/lista_clientes.html', {
        'clientes': clientes
    })


def novo_cliente(request):
    if request.method == 'POST':
        formulario = ClienteForm(request.POST)

        if formulario.is_valid():
            formulario.save()
            return redirect('lista_clientes')
    else:
        formulario = ClienteForm()

    return render(request, 'tarefas/novo_cliente.html', {
        'formulario': formulario
    })


