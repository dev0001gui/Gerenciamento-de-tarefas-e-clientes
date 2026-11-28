
from django.db import models


class Categoria(models.Model):
    nome = models.CharField(max_length=50, unique=True)
    descricao = models.TextField(blank=True, null=True)
    criada_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome


class Tarefa(models.Model):

    PRIORIDADES = [
        ("B", "Baixa"),
        ("M", "Média"),
        ("A", "Alta"),
    ]

    STATUS = [
        ("P", "Pendente"),
        ("E", "Em andamento"),
        ("C", "Concluída"),
    ]

    titulo = models.CharField(max_length=100)
    descricao = models.TextField(blank=True, null=True)
    prioridade = models.CharField(
        max_length=10,
        choices=PRIORIDADES,
        default="M"
    )
    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default="P"
    )
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        related_name="tarefas"
    )
    prazo = models.DateTimeField(blank=True, null=True)
    cliente = models.ForeignKey(
        "Cliente",
        on_delete=models.PROTECT,
        related_name="tarefas",
        blank=True,
        null=True
    )
    def __str__(self):
        return self.titulo

class Cliente(models.Model):
    nome = models.CharField(max_length=150)
    email = models.EmailField(blank=True)
    telefone = models.CharField(max_length=20, blank=True)
    cpf_cnpj = models.CharField(max_length=18, blank=True)
    endereco = models.CharField(max_length=200, blank=True)
    observacoes = models.TextField(blank=True)
    data_cadastro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome
