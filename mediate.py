from flask import Flask, request, jsonify,render_template
import pandas as pd
import joblib
import os

app = Flask(__name__)

# Load the trained Random Forest model
model_path = "random_forest_model.pkl"
if not os.path.exists(model_path):
    raise FileNotFoundError("Model file not found! Ensure 'random_forest_model.pkl' exists in the same directory.")

with open(model_path, "rb") as file:
    model = joblib.load(file)

@app.route('/')
def home():
    return "Loan Default Prediction API is running!"

# 📂 Upload CSV and Get Predictions
@app.route('/predict', methods=['GET','POST'])
def predict():
    if request.method == 'GET':
        return render_template(r'input.html')  # Show the upload form

    if request.method == 'POST':
        if 'file' not in request.files:
            return "No file uploaded!", 400
# 🌎 Run API Server
if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
