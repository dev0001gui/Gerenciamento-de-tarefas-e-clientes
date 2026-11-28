
from django.shortcuts import render, redirect, get_object_or_404
from .models import Tarefa
from .forms import TarefaForm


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

