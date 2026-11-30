from flask import Flask, render_template, request
import joblib
import numpy as np
import pandas as pd

app = Flask(__name__)

# Load trained model
model = joblib.load('loan_eligibility_xgb_model.pkl')

# Define the home and form pages
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/loan')
def loan_form():
    return render_template('loan.html')

@app.route('/predict', methods=['POST'])
def predict():
    if request.method == 'POST':
        # Get form data
        gender = request.form['Gender']
        married = request.form['Married']
        dependents = request.form['Dependents']
        education = request.form['Education']
        self_employed = request.form['Self_Employed']
        applicant_income = float(request.form['ApplicantIncome'])
        coapplicant_income = float(request.form['CoapplicantIncome'])
        loan_amount = float(request.form['LoanAmount'])
        loan_term = float(request.form['Loan_Amount_Term'])
        credit_history = float(request.form['Credit_History'])
        property_area = request.form['Property_Area']

        # One-hot encode categorical variables (as model was trained)
        df = pd.DataFrame([{
            'Gender': gender,
            'Married': married,
            'Dependents': dependents,
            'Education': education,
            'Self_Employed': self_employed,
            'ApplicantIncome': applicant_income,
            'CoapplicantIncome': coapplicant_income,
            'LoanAmount': loan_amount,
            'Loan_Amount_Term': loan_term,
            'Credit_History': credit_history,
            'Property_Area': property_area
        }])

        # Match training preprocessing (if any)
        df_encoded = pd.get_dummies(df)
        
        # Ensure same columns order as training (adjust this list to match your model's training data)
        expected_cols = ['ApplicantIncome', 'CoapplicantIncome', 'LoanAmount', 'Loan_Amount_Term',
                         'Credit_History', 'Gender_Female', 'Gender_Male', 'Married_No', 'Married_Yes',
                         'Dependents_0', 'Dependents_1', 'Dependents_2', 'Dependents_3+',
                         'Education_Graduate', 'Education_Not Graduate',
                         'Self_Employed_No', 'Self_Employed_Yes',
                         'Property_Area_Rural', 'Property_Area_Semiurban', 'Property_Area_Urban']
        
        for col in expected_cols:
            if col not in df_encoded:
                df_encoded[col] = 0  # add missing dummy column with 0
        
        df_encoded = df_encoded[expected_cols]

        # Prediction
        prediction = model.predict(df_encoded)[0]
        result = "✅ Eligible" if prediction == 1 else "❌ Not Eligible"

        return render_template("result.html", result=result)

if __name__ == '__main__':
    app.run(debug=True)
