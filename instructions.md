# 🎓 Desafio: API de Predição de Evasão com Regressão Logística + FastAPI

## 📋 Contexto Geral

Uma faculdade quer prever o risco de evasão de alunos no final do primeiro semestre. Você deverá desenvolver uma solução completa de Machine Learning com uma API RESTful.

## 🎯 Objetivos

### Parte 1 - Modelo de Regressão Logística
### Parte 2 - API com FastAPI no Padrão MVC

## 📊 Parte 1 - Modelo de Machine Learning

### 1. Dataset

**Variável Alvo:**
- `evasao_ate_1ano`
  - `1` = evadiu até o final do 1º ano
  - `0` = permaneceu

**Variáveis de Entrada:**
- `idade`
- `sexo` (M, F)
- `tipo_escola_medio` (publica, privada)
- `nota_enem`
- `renda_familiar`
- `trabalha` (0 ou 1)
- `horas_trabalho_semana`
- `reprovacoes_1_sem`
- `bolsista` (0 ou 1)
- `distancia_campus_km`

### 2. Tarefas de ML

#### ✅ Pré-processamento
- **Tratamento de dados ausentes**
- **Codificação de variáveis categóricas**
- **Divisão treino/teste** (70/30, estratificado)

#### ✅ Treinamento
- **Modelo**: Regressão Logística (scikit-learn)

#### ✅ Avaliação
- **Métricas**:
  - ✅ Acurácia
  - ✅ Recall
  - ✅ Precision
  - ✅ F1-Score
  - ✅ AUC-ROC (com curva ROC)

#### ✅ Persistência
- **Salvar modelo**: `model/logistic_model.pkl` (joblib/pickle)

### 🚀 Entrega Parcial 1

**Arquivo**: `train_model.py` ou `.ipynb`

**Funcionalidades:**
- 📥 Leitura dos dados
- 🎯 Treinamento do modelo
- 💾 Salvamento do modelo para uso na API

---

## 🌐 Parte 2 - API FastAPI (Padrão MVC)

### 3. 🗂️ Estrutura de Pastas

```
app/
├── main.py                 # Ponto de entrada da aplicação
├── core/
│   └── config.py           # Configurações gerais
├── models/
│   └── student.py          # Entidades de domínio
├── schemas/
│   ├── student_schema.py   # Schemas Pydantic
│   └── prediction_schema.py
├── controllers/
│   └── prediction_controller.py  # Lógica de negócio
├── views/
│   └── prediction_view.py  # Definição de rotas
├── services/
│   └── ml_service.py       # Serviço de ML
├── model/
│   └── logistic_model.pkl  # Modelo treinado
└── data/
    └── alunos.csv          # Dataset (opcional)
```

### 4. 📡 Endpoints Obrigatórios

#### 4.1 `GET /health`
**Objetivo**: Checar status da API

**Resposta**:
```json
{
  "status": "ok",
  "model_loaded": true
}
```

#### 4.2 `POST /predict`
**Objetivo**: Prever evasão de um aluno

**Request**:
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

**Response**:
```json
{
  "prob_evasao": 0.78,
  "classe_prevista": 1,
  "threshold": 0.5
}
```

#### 4.3 `POST /predict_batch` 🚀
**Objetivo**: Previsão em lote para múltiplos alunos

### 5. 🏗️ Arquitetura MVC

#### **Model (M)**
- **Schemas Pydantic** (`StudentInput`, `PredictionOutput`)
- **Entidade de domínio**: `Student`
- **Serviço ML**: `ml_service.py`

#### **View (V)**
- **Rotas FastAPI** (`prediction_view.py`)
- Validação de requests
- Chamada ao controller

#### **Controller (C)**
- **Orquestração** (`prediction_controller.py`)
- Transformação de dados
- Aplicação do threshold
- Montagem da resposta

### 6. ⚙️ Requisitos Técnicos

#### ✅ Documentação Automática
- FastAPI `/docs` com schemas documentados

#### ✅ Tratamento de Erros
- `422` para campos obrigatórios faltantes
- `500` para erros internos do modelo

#### ✅ Configuração
- `core/config.py` para centralização de settings

#### ✅ Execução
```bash
uvicorn app.main:app --reload
```

---

## 📦 Entregáveis Finais

### 1. 🧠 Código de Treinamento
- `train_model.py` ou `.ipynb`
- Pré-processamento completo
- Treinamento e avaliação
- Modelo salvo

### 2. 🚀 Projeto FastAPI
- Estrutura MVC organizada
- Endpoints funcionais
- `README.md` com instruções

### 3. 📸 Documentação
- Print da documentação `/docs`

---

## 🎯 Métricas de Sucesso

| Métrica | Valor Mínimo Esperado |
|---------|---------------------|
| **AUC-ROC** | > 0.75 |
| **Recall** | > 0.70 |
| **Precision** | > 0.65 |
| **F1-Score** | > 0.68 |

---

## 🔧 Tecnologias Utilizadas

- **Python 3.8+**
- **FastAPI**
- **Scikit-learn**
- **Pydantic**
- **Joblib/Pickle**
- **Uvicorn**

---

> 💡 **Dica**: Este projeto demonstra habilidades completas em ML Engineering, desde o treinamento do modelo até a deployment em produção com boas práticas de arquitetura!