from django.db import models
from django.contrib.auth.models import User

class Tarefa(models.Model):
    STATUS_CHOICES = (
        ('pendente', 'Pendente'),
        ('em_andamento', 'Em andamento'),
        ('concluida', 'Concluída'),
    )
    
    titulo = models.CharField(max_length=200)
    descricao = models.TextField(blank=True)
    data_criacao = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    responsavel = models.ForeignKey(User, related_name='tarefas_proprias', on_delete=models.CASCADE)
    atribuida_para = models.ForeignKey(User, related_name='tarefas_atribuidas', on_delete=models.CASCADE, null=True, blank=True)
    
    def __str__(self):
        return self.titulo