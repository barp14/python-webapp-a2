from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('registrar/', views.registrar, name='registrar'),
    path('tarefa/criar/', views.tarefa_criar, name='tarefa_criar'),
    path('tarefa/<int:pk>/', views.tarefa_detalhe, name='tarefa_detalhe'),
    path('tarefa/<int:pk>/editar/', views.tarefa_editar, name='tarefa_editar'),
    path('tarefa/<int:pk>/excluir/', views.tarefa_excluir, name='tarefa_excluir'),
]