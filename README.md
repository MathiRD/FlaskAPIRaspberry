# Flask API – Refatorada

> **DESENVOLVIDO POR:**  
> **MATHEUS DURIGON — 1134695**  
> **ERICK DE NARDI — 1134724**

---

## Visão geral

API REST construída com **Flask 3** e **SQLite**, com autenticação via **JWT** feito à mão (sem bibliotecas externas), seguindo separação em camadas. Possui interface web integrada acessível pelo navegador.

```
app/
├── config.py            # Configurações centralizadas
├── database.py          # Conexão e inicialização do banco
├── auth_middleware.py   # Decorator de proteção de rotas
├── static/
│   └── index.html       # Interface web (login, registro, CRUD)
├── repositories/        # Camada de dados (SQL puro)
│   ├── data_repository.py
│   └── user_repository.py
├── services/            # Regras de negócio
│   ├── data_service.py
│   └── auth_service.py
└── routes/              # Camada HTTP (Blueprints)
    ├── auth_routes.py
    ├── data_routes.py
    └── ui_routes.py
```

---

## Pré-requisitos

- Python 3.11+
- pip

---

## Instalação

```bash
# Clone o repositório
git clone <url-do-repo>
cd flask_api

# Crie e ative o ambiente virtual
python3 -m venv venv
source venv/bin/activate        # Linux / macOS / Raspberry Pi

# Instale as dependências
pip install -r requirements.txt
```

---

## Execução

```bash
python run.py
```

A API estará disponível em `http://0.0.0.0:5000`.  
A interface web estará em `http://IP-DA-RASP:5000/`.

---

## Interface Web

Acesse `http://IP-DA-RASP:5000/` no navegador para usar a interface visual com:
- Registro de usuário
- Login com geração de token JWT
- Inserção de registros
- Listagem de todos os registros
- Remoção de registros

---

## Rotas da API

### Autenticação

| Método | Endpoint         | Descrição              | Autenticação |
|--------|------------------|------------------------|--------------|
| POST   | `/auth/register` | Cria um novo usuário   | Não          |
| POST   | `/auth/login`    | Retorna um token JWT   | Não          |

### Dados

| Método | Endpoint          | Descrição               | Autenticação |
|--------|-------------------|-------------------------|--------------|
| GET    | `/data/`          | Lista todos os registros| Bearer JWT   |
| POST   | `/data/`          | Cria um novo registro   | Bearer JWT   |
| DELETE | `/data/<id>`      | Remove um registro      | Bearer JWT   |

---

## Melhorias implementadas

| # | O que foi feito |
|---|-----------------|
| 1 | **Separação em camadas** – Repository (SQL), Service (regras), Routes (HTTP) |
| 2 | **Application Factory** – `create_app()` para facilitar testes e ambientes |
| 3 | **Blueprints** – rotas de auth, data e UI isoladas em módulos próprios |
| 4 | **Autenticação JWT** – implementada sem dependências externas, com PBKDF2 para senhas |
| 5 | **Conexão segura** – `get_db()` com `g` do Flask + `teardown_appcontext` |
| 6 | **Validações** – na camada de serviço, não na rota |
| 7 | **Novas rotas** – `DELETE /data/<id>`, `POST /auth/register`, `POST /auth/login` |
| 8 | **Configuração centralizada** – `config.py` + suporte a variáveis de ambiente |
| 9 | **Interface web** – página HTML integrada para uso sem ferramentas externas |
