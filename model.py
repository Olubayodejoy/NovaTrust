"""Reproducible historical-label classification experiment; not a lending system."""
from pathlib import Path
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_val_score
from sklearn.metrics import balanced_accuracy_score, accuracy_score, classification_report

FEATURES = ['ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 'Loan_Amount_Term', 'Credit_History']
DATA = Path(__file__).parent / 'data' / 'loan_data_set.csv'

def train():
    data = pd.read_csv(DATA).drop_duplicates()
    x = data[FEATURES]
    y = data['Loan_Status'].map({'Y': 1, 'N': 0})
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=.2, random_state=42, stratify=y)
    candidates = {
        'Logistic regression': LogisticRegression(class_weight='balanced', max_iter=1000, random_state=42),
        'Random forest': RandomForestClassifier(n_estimators=200, min_samples_leaf=5, class_weight='balanced', random_state=42, n_jobs=1),
    }
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    pipelines = {name: Pipeline([('prep', Pipeline([('impute', SimpleImputer(strategy='median')), ('scale', StandardScaler())])), ('classifier', estimator)]) for name, estimator in candidates.items()}
    scores = {name: float(cross_val_score(p, x_train, y_train, cv=cv, scoring='balanced_accuracy').mean()) for name, p in pipelines.items()}
    name = max(scores, key=scores.get)
    model = pipelines[name].fit(x_train, y_train)
    pred = model.predict(x_test)
    metrics = {'model': name, 'rows': len(data), 'test_rows': len(y_test), 'accuracy': float(accuracy_score(y_test, pred)), 'balanced_accuracy': float(balanced_accuracy_score(y_test, pred)), 'cv': scores, 'report': classification_report(y_test, pred, output_dict=True, zero_division=0)}
    return model, metrics

if __name__ == '__main__':
    import json
    _, metrics = train()
    print(json.dumps(metrics, indent=2))
