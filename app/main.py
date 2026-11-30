from fastapi import FastAPI
from pathlib import Path
import pandas as pd
import joblib

from app.schemas import ClienteInput
from src.features import criar_features

app = FastAPI(
    title="API - Previsão de Churn",
    description="API para identificar clientes com risco de abandono.",
    version="1.0.0"
)

CAMINHO_MODELO = (
    Path(__file__).resolve().parents[1]
    / "models"
    / "modelo_churn.pkl"
)

artefato = joblib.load(CAMINHO_MODELO)
modelo = artefato["modelo"]
threshold = artefato["threshold"]


@app.get("/health")
def health():
    return {"status": "API funcionando"}


@app.post("/predict")
def predict(cliente: ClienteInput):
    dados = pd.DataFrame([cliente.model_dump()])
    dados = criar_features(dados)

    probabilidade = float(
        modelo.predict_proba(dados)[0, 1]
    )

    risco = "Alto" if probabilidade >= threshold else "Baixo"

    if risco == "Alto":
        acao = "Realizar campanha de retenção personalizada."
    else:
        acao = "Manter acompanhamento e relacionamento."

    return {
        "probabilidade_churn": round(probabilidade, 4),
        "risco": risco,
        "acao_recomendada": acao,
        "threshold_utilizado": threshold
    }
