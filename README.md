# Projeto de Previsão de Churn — E-commerce

## Sobre o projeto

Este projeto tem como objetivo desenvolver uma solução de Machine Learning para identificar clientes com maior probabilidade de cancelar ou abandonar os serviços de um e-commerce.

A partir de dados de comportamento e relacionamento dos clientes, foi desenvolvido um modelo de classificação capaz de estimar o risco de churn e apoiar estratégias de retenção.

## Objetivos

- Analisar o comportamento dos clientes.
- Identificar padrões associados ao cancelamento.
- Realizar tratamento e preparação dos dados.
- Treinar e comparar modelos de Machine Learning.
- Avaliar o desempenho utilizando métricas de classificação.
- Desenvolver uma API para disponibilizar as previsões.

## Tecnologias utilizadas

- Python
- Pandas e NumPy
- Matplotlib e Seaborn
- Scikit-learn
- Imbalanced-learn
- FastAPI
- Pydantic
- Joblib
- Jupyter Notebook
- Git e GitHub

## Etapas do projeto

1. **Análise exploratória:** investigação das características dos dados, distribuição das variáveis, correlações e identificação de problemas.
2. **Preparação dos dados:** tratamento de valores ausentes, padronização de categorias e engenharia de atributos.
3. **Modelagem:** treinamento e comparação de modelos de classificação.
4. **Avaliação:** análise de Precision, Recall, F1-score e matriz de confusão.
5. **Ajuste de threshold:** escolha do limite de classificação considerando a importância de identificar clientes com risco de churn.
6. **Deploy:** disponibilização do modelo por meio de uma API desenvolvida com FastAPI.

## Modelo final

O modelo selecionado foi Random Forest, com profundidade máxima de 20 e threshold de classificação de 0,4.

O threshold foi definido priorizando a identificação de clientes com risco de abandono, buscando reduzir a quantidade de clientes em churn que não seriam identificados pelo modelo.

## API

A API disponibiliza dois endpoints:

- `GET /health`: verifica se a API está funcionando.
- `POST /predict`: recebe os dados de um cliente e retorna a probabilidade de churn, classificação de risco e ação recomendada.

A documentação interativa pode ser acessada em:

`http://127.0.0.1:8000/docs`

## Como executar o projeto

Clone o repositório:

```bash
git clone https://github.com/LucasNdr01/Projeto_Ecommerce_Churn.git
```

Entre na pasta:

```bash
cd Projeto_Ecommerce_Churn
```

Instale as dependências:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn imbalanced-learn fastapi uvicorn joblib
```

Execute a API:

```bash
uvicorn app.main:app --reload
```

Acesse a documentação:

`http://127.0.0.1:8000/docs`

## Estrutura do projeto

```text
Projeto_Ecommerce_Churn/
│
├── app/
│   ├── main.py
│   └── schemas.py
│
├── data/
│   └── E Commerce Dataset.xlsx - E Comm.csv
│
├── models/
│   └── modelo_churn.pkl
│
├── src/
│   └── features.py
│
├── Projeto_Ecommerce_Churn.ipynb
└── README.md
```

Lucas Nunes da Rosa

Projeto desenvolvido para aplicação prática de conceitos de Análise de Dados, Engenharia de Dados e Machine Learning.