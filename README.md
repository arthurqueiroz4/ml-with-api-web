# 🎓 Evasão Prediction API

API RESTful para previsão de risco de evasão escolar utilizando Regressão Logística. Desenvolvida com FastAPI seguindo arquitetura MVC.

## 📋 Funcionalidades

- **Previsão de Evasão**: Endpoint para calcular a probabilidade de um aluno evadir.
- **Health Check**: Monitoramento do status da API e carregamento do modelo.
- **Documentação Automática**: Swagger UI integrado.

## 🚀 Como Executar

### Pré-requisitos

- Python 3.8+
- Make (opcional, para automação)

### Instalação

Instale as dependências do projeto:

```bash
make install
# ou
pip install -r requirements.txt
```

### Gerar Dados e Treinar Modelo

Antes de rodar a API, você precisa garantir que o modelo treinado existe:

```bash
# 1. Gerar dataset simulado
make generate_data

# 2. Treinar o modelo
make train
```

### Rodar a API

Inicie o servidor de desenvolvimento:

```bash
make run
# ou
uvicorn app.main:app --reload
```

A API estará disponível em: `http://localhost:8000`

## 📚 Documentação da API

Acesse `http://localhost:8000/docs` para visualizar a documentação interativa (Swagger UI) e testar os endpoints.

## 🏗️ Arquitetura (MVC)

O projeto segue o padrão Model-View-Controller:

- **Model**: `app/models` (Entidades) e `app/schemas` (Dados/Validação). `ml_service` atua como a camada de acesso aos dados (modelo ML).
- **View**: `app/views` (Definição de rotas/endpoints).
- **Controller**: `app/controllers` (Lógica de negócio e orquestração).

## 🧪 Exemplo de Requisição

**POST** `/predict`

```json
{
  "idade": 19,
  "sexo": "F",
  "tipo_escola_medio": "publica",
  "nota_enem": 650.5,
  "renda_familiar": 2.0,
  "trabalha": 1,
  "horas_trabalho_semana": 30,
  "reprovacoes_1_sem": 2,
  "bolsista": 0,
  "distancia_campus_km": 12.3
}
```

