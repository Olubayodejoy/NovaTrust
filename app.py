from pathlib import Path
import pandas as pd
from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import Literal
from model import train, FEATURES

ROOT = Path(__file__).parent
app = FastAPI(title='NovaTrust · Educational ML Lab')
model, metrics = train()
app.mount('/static', StaticFiles(directory=ROOT / 'static'), name='static')

class Scenario(BaseModel):
    ApplicantIncome: float = Field(ge=150, le=81000, allow_inf_nan=False)
    CoapplicantIncome: float = Field(ge=0, le=41667, allow_inf_nan=False)
    LoanAmount: float = Field(ge=9, le=700, allow_inf_nan=False)
    Loan_Amount_Term: Literal[12, 36, 60, 84, 120, 180, 240, 300, 360, 480]
    Credit_History: Literal[0, 1]
    fictional: Literal[True]

@app.get('/')
def home():
    return FileResponse(ROOT / 'static' / 'index.html', headers={'Cache-Control': 'no-cache'})

@app.get('/api/metrics')
def get_metrics():
    return {**metrics, 'release': 'research-audit-1'}

@app.post('/api/scenario')
def predict(scenario: Scenario):
    row = pd.DataFrame([scenario.model_dump()], columns=FEATURES)
    probability = float(model.predict_proba(row)[0, 1])
    predicted_class = int(model.predict(row)[0])
    return {'score': probability, 'predicted_class': predicted_class,
            'prediction': 'Predicted Eligible' if predicted_class == 1 else 'Predicted Not Eligible',
            'model': metrics['model']}
