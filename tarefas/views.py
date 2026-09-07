from django.shortcuts import render

def lista_tarefas(request):
    return render(request, 'tarefas/lista_tarefas.html')