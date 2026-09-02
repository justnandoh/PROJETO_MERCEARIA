# 🛒 PROJETO MERCEARIA

Sistema de gerenciamento para mercearia desenvolvido em Python, focado em organização modular, separação de responsabilidades (padrão MVC) e persistência de dados.

## 🚀 Funcionalidades
- **Gestão de Categorias**: Cadastro, consulta e controle de tipos de produtos.
- **Gestão de Fornecedores**: Registro e organização de parceiros comerciais.
- **Gestão de Funcionários**: Controle de acesso e dados da equipe.
- **Persistência de Dados**: Armazenamento e leitura automática em arquivos JSON.

## 🛠️ Tecnologias Utilizadas
- **Linguagem**: Python 3.x
- **Arquitetura**: Padrão MVC (Model-View-Controller) com camada DAO
- **Armazenamento**: JSON
- **Controle de Versão**: Git

## 📂 Estrutura do Projeto
```text
PROJETO_MERCEARIA/
├── controllers/      # Regras de negócio e intermediação
├── dao/              # Acesso e gravação de dados (JSON)
├── models/           # Classes e entidades do sistema
├── views/            # Interface de linha de comando (CLI)
├── main.py           # Ponto de entrada do sistema
└── .gitignore        # Arquivos ignorados pelo Git