"""Regression check for the fictional scenario application, not a lending assessment."""
from fastapi.testclient import TestClient
from app import app, model
from model import FEATURES
import pandas as pd

client = TestClient(app)
base = dict(ApplicantIncome=5000, CoapplicantIncome=1500, LoanAmount=130,
            Loan_Amount_Term=360, Credit_History=1, fictional=True)
cases = [base, dict(base, Credit_History=0), dict(base, ApplicantIncome=3000,
         CoapplicantIncome=0, LoanAmount=80, Loan_Amount_Term=180),
         dict(base, ApplicantIncome=9000, CoapplicantIncome=2000, LoanAmount=300, Loan_Amount_Term=480)]

if __name__ == '__main__':
    outputs = []
    for case in cases:
        response = client.post('/api/scenario', json=case)
        assert response.status_code == 200, response.text
        result = response.json()
        row = pd.DataFrame([case], columns=FEATURES)
        assert result['predicted_class'] == int(model.predict(row)[0])
        assert abs(result['score'] - float(model.predict_proba(row)[0, 1])) < 1e-12
        outputs.append(result)
        print(f"{result['prediction']}: {result['score']:.2%}")
    assert len({x['predicted_class'] for x in outputs}) == 2
    assert len({round(x['score'], 6) for x in outputs}) > 1
    assert client.post('/api/scenario', json=dict(base, fictional=False)).status_code == 422
    assert client.post('/api/scenario', json=dict(base, LoanAmount=-5)).status_code == 422
    assert client.post('/api/scenario', json=dict(base, LoanAmount=701)).status_code == 422
    assert client.get('/api/metrics').json()['release'] == 'research-audit-1'
    print('All prediction and validation checks passed.')
