from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .models import Tarefa
from .forms import TarefaForm

def registrar(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})

@login_required
def dashboard(request):
    tarefas_proprias = Tarefa.objects.filter(responsavel=request.user)
    tarefas_atribuidas = Tarefa.objects.filter(atribuida_para=request.user)
    return render(request, 'tasks/dashboard.html', {
        'tarefas_proprias': tarefas_proprias,
        'tarefas_atribuidas': tarefas_atribuidas
    })

@login_required
def tarefa_criar(request):
    if request.method == 'POST':
        form = TarefaForm(request.POST)
        if form.is_valid():
            tarefa = form.save(commit=False)
            tarefa.responsavel = request.user
            tarefa.save()
            return redirect('dashboard')
    else:
        form = TarefaForm()
    return render(request, 'tasks/task_form.html', {'form': form})

@login_required
def tarefa_detalhe(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    return render(request, 'tasks/task_detail.html', {'tarefa': tarefa})

@login_required
def tarefa_editar(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    if request.method == 'POST':
        form = TarefaForm(request.POST, instance=tarefa)
        if form.is_valid():
            form.save()
            return redirect('tarefa_detalhe', pk=tarefa.pk)
    else:
        form = TarefaForm(instance=tarefa)
    return render(request, 'tasks/task_form.html', {'form': form})

@login_required
def tarefa_excluir(request, pk):
    tarefa = get_object_or_404(Tarefa, pk=pk)
    if request.method == 'POST':
        tarefa.delete()
        return redirect('dashboard')
    return render(request, 'tasks/task_confirm_delete.html', {'tarefa': tarefa})