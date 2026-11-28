
from django import forms
from .models import Tarefa, Cliente


class TarefaForm(forms.ModelForm):
    class Meta:
        model = Tarefa
        fields = [
            'titulo',
            'descricao',
            'categoria',
            'cliente',
            'prioridade',
            'status',
            'prazo'
        ]

        widgets = {
            'prazo': forms.DateTimeInput(
                attrs={'type': 'datetime-local'},
                format='%Y-%m-%dT%H:%M'
            )
        }


class ClienteForm(forms.ModelForm):
    class Meta:
        model = Cliente
        fields = [
            'nome',
            'email',
            'telefone',
            'cpf_cnpj',
            'endereco',
            'observacoes'
        ]
