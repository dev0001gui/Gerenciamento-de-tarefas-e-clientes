
from django import forms
from .models import Tarefa, Cliente, Categoria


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
       
class CategoriaForm(forms.ModelForm):
    class Meta:
        model = Categoria
        fields = ['nome', 'descricao']
