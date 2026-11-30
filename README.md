# NovaTrust V2 — Loan ML Research Lab
https://novatrust-vf5z.onrender.com/
A fictional banking-inspired portfolio application by Joy Olubayode. The interactive form runs a real classifier on fictional scenarios. It is solely an educational demonstration of historical dataset label prediction, not a real bank or lending decision service. Never enter real applicant information.

## Run locally (Windows / VS Code)

Open the extracted `NovaTrust_V2` folder in VS Code. In its terminal:

```powershell
py -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
.venv\Scripts\python -m uvicorn app:app --host 127.0.0.1 --port 8000
```

Open [http://127.0.0.1:8000](https://novatrust-vf5z.onrender.com/) in your browser. Load a fictional example, adjust values, confirm fictional use and run the experiment. The result shows the model's binary classification (Predicted Eligible or Predicted Not Eligible) and its estimated probability of the positive historical label. These are historical-label predictions for fictional scenarios, not actual lending decisions. To stop, press Ctrl+C.

## Project structure

- `static/`: redesigned responsive HTML, CSS and JavaScript
- `app.py`: FastAPI backend, input validation and model inference
- `model.py`: repeatable training and evaluation (run `python model.py` to see metrics)
- `data/`: original training dataset supplied by the project owner
- `legacy/`: untouched original notebook, application templates and model for comparison; the V2 app does not load the legacy pickle.

## Methodology and limitations

The original project used XGBoost and demographic inputs. V2 compares logistic regression and random forest using five financial fields only, stratified 80/20 split, stratified five-fold training-only cross-validation and balanced accuracy. Missing values are fitted within the pipeline, avoiding the earlier pre-split imputation problem. The test split is used only for evaluation. The output is an uncalibrated historical-label probability, not risk, repayment likelihood, or actual loan eligibility. Removing demographic inputs does not establish fairness; the historical labels and financial proxies may reflect bias. Dataset units and provenance need independent verification before any further use. Do not use this system for actual lending or screening. No form contents are intentionally stored by the application.

## GitHub

Create a new empty repository named `NovaTrust-V2`. Review the dataset's provenance and redistribution license before publishing it; do not publish it if license is uncertain. Start with a private repo. In the project folder:

```bash
git init
git add .
git commit -m "Build NovaTrust V2 educational ML demo"
git branch -M main
git remote add origin YOUR_NEW_REPOSITORY_URL
git push -u origin main
```

For hosting, use a Python-capable host with start command `uvicorn app:app --host 0.0.0.0 --port $PORT`. Static-only Netlify hosting cannot directly run this Python backend. Keep this project clearly marked as a fictional research demo.
