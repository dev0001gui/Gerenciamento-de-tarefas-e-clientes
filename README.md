
# Tarefinhas IF

## Sobre o projeto

O Tarefinhas IF é um sistema web de gerenciamento de tarefas
e clientes, desenvolvido como projeto da disciplina de
Programação para Internet do IFRN.

O objetivo do sistema é facilitar a organização de tarefas,
clientes, categorias, prazos e prioridades.

## Funcionalidades

- Cadastro, edição, listagem e exclusão de tarefas.
- Cadastro, edição, listagem e exclusão de clientes.
- Gerenciamento de categorias.
- Definição de prioridades e prazos.
- Controle do status das tarefas.
- Pesquisa de tarefas pelo título.
- Filtros por prioridade, status e categoria.
- Login e logout de usuários.
- Controle de acesso às páginas.
- Painel administrativo.

## Tecnologias utilizadas

- Python
- Django
- HTML
- CSS
- JavaScript
- SQLite
- Git e GitHub

## Pré-requisitos

- Python instalado.
- Git instalado.
- Terminal ou PowerShell.

## Instalação e execução

Clone o repositório:

```bash
git clone https://github.com/dev0001gui/Gerenciamento-de-tarefas-e-clientes.git
```

Entre na pasta do projeto:

```bash
cd Gerenciamento-de-tarefas-e-clientes
```

Crie o ambiente virtual:

```bash
python -m venv venv
```

Ative o ambiente virtual no Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute as migrações:

```bash
python manage.py migrate
```

Crie um usuário administrador:

```bash
python manage.py createsuperuser
```

Inicie o servidor:

```bash
python manage.py runserver
```

Acesse o sistema pelo navegador:

http://127.0.0.1:8000/

## Banco de dados

O sistema utiliza SQLite e possui três modelos principais:

- Tarefa
- Cliente
- Categoria

As tarefas podem estar relacionadas a clientes e categorias.

## Controle de acesso

O sistema exige autenticação para acessar suas funcionalidades.
Os registros são compartilhados entre os usuários autenticados.

## Integrantes

- Guilherme Paulo de Macedo
- Renato Costa
- Igor Luis

## Informações acadêmicas

Instituição: IFRN - Campus São Gonçalo do Amarante

Turma: INFO 3M

Disciplina: Programação para Internet
