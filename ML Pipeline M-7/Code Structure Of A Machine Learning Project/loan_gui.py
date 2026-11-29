"""
Loan Approval Predictor - simple GUI
Run the notebook (loan_decision_tree.ipynb) first so that loan_model.pkl exists
in the same folder, then run:  python loan_gui.py
"""
import os
import tkinter as tk
from tkinter import ttk, messagebox

import joblib
import pandas as pd

# ---------- Load the saved model ----------
MODEL_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "loan_model.pkl")
bundle = joblib.load(MODEL_PATH)
model = bundle["model"]
columns = bundle["columns"]


def predict(applicant: dict):
    """Turn raw inputs into the same columns used in training, then predict."""
    row = pd.DataFrame([applicant])
    row = pd.get_dummies(row)
    row = row.reindex(columns=columns, fill_value=0)   # match training columns
    label = model.predict(row)[0]
    prob = dict(zip(model.classes_, model.predict_proba(row)[0]))
    return label, prob


# ---------- Input fields ----------
# (label, column name, widget type, default / options)
NUMBER_FIELDS = [
    ("Age", "Age", 35),
    ("Years Employed", "Years_Employed", 8),
    ("Dependents", "Dependents", 1),
    ("Annual Income (BDT)", "Annual_Income_BDT", 800000),
    ("Loan Amount (BDT)", "Loan_Amount_BDT", 1500000),
    ("Loan Term (Months)", "Loan_Term_Months", 36),
    ("Credit Score (300-850)", "Credit_Score", 680),
    ("Existing Loans", "Existing_Loans", 0),
    ("Debt-to-Income (e.g. 0.35)", "Debt_to_Income", 0.35),
]
CHOICE_FIELDS = [
    ("Education", "Education", ["SSC", "HSC", "Graduate", "Postgraduate"]),
    ("Employment Type", "Employment_Type", ["Salaried", "Self-Employed", "Business"]),
    ("Property Area", "Property_Area", ["Urban", "Semi-Urban", "Rural"]),
    ("Collateral", "Collateral", ["Yes", "No"]),
    ("Previous Default", "Previous_Default", ["No", "Yes"]),
]

root = tk.Tk()
root.title("Loan Approval Predictor")
root.resizable(False, False)

frame = ttk.Frame(root, padding=20)
frame.grid()
ttk.Label(frame, text="Loan Approval Predictor", font=("Segoe UI", 14, "bold")).grid(
    row=0, column=0, columnspan=2, pady=(0, 15))

inputs = {}
r = 1
for label, col, default in NUMBER_FIELDS:
    ttk.Label(frame, text=label).grid(row=r, column=0, sticky="w", pady=3)
    var = tk.StringVar(value=str(default))
    ttk.Entry(frame, textvariable=var, width=22).grid(row=r, column=1, pady=3)
    inputs[col] = var
    r += 1

for label, col, options in CHOICE_FIELDS:
    ttk.Label(frame, text=label).grid(row=r, column=0, sticky="w", pady=3)
    var = tk.StringVar(value=options[0])
    ttk.Combobox(frame, textvariable=var, values=options, state="readonly", width=19).grid(
        row=r, column=1, pady=3)
    inputs[col] = var
    r += 1

result_label = ttk.Label(frame, text="", font=("Segoe UI", 13, "bold"))


def on_predict():
    applicant = {}
    try:
        for _, col, _ in NUMBER_FIELDS:
            applicant[col] = float(inputs[col].get())
    except ValueError:
        messagebox.showerror("Invalid input", f"Please enter a number for {col}.")
        return
    for _, col, _ in CHOICE_FIELDS:
        applicant[col] = inputs[col].get()
    applicant["Previous_Default"] = 1 if applicant["Previous_Default"] == "Yes" else 0

    label, prob = predict(applicant)
    colour = "green" if label == "Approved" else "red"
    result_label.config(text=f"{label}  ({prob[label]:.0%} confidence)", foreground=colour)


ttk.Button(frame, text="Predict", command=on_predict).grid(
    row=r, column=0, columnspan=2, pady=(15, 5), sticky="ew")
result_label.grid(row=r + 1, column=0, columnspan=2, pady=5)

root.mainloop()
