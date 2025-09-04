from django import forms
from .models import Tarefa
from django.contrib.auth.models import User

class TarefaForm(forms.ModelForm):
    class Meta:
        model = Tarefa
        fields = ['titulo', 'descricao', 'status', 'atribuida_para']
        
    def __init__(self, *args, **kwargs):
        super(TarefaForm, self).__init__(*args, **kwargs)
        self.fields['atribuida_para'].queryset = User.objects.all()
        self.fields['atribuida_para'].required = False