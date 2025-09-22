from flask import Flask, request, jsonify
from flask_jwt_extended import JWTManager, create_access_token, jwt_required
import pickle
import numpy as np

app = Flask(__name__)

# 🔐 Configure JWT Secret Key
app.config["JWT_SECRET_KEY"] = "your_secret_key_here"
jwt = JWTManager(app)

# ✅ Load the trained Random Forest model
with open("random_forest_model.pkl", "rb") as file:  # Open in binary mode
    model = pickle.load(file)

# ✅ User Login (Generate JWT Token)
@app.route('/login', methods=['POST'])
def login():
    credentials = request.json
    if credentials.get("username") == "admin" and credentials.get("password") == "password123":
        token = create_access_token(identity="admin")
        return jsonify({"access_token": token}), 200
    return jsonify({"message": "Invalid credentials"}), 401

# 🏆 Compute Credit Score (Using Random Forest Model)
@app.route('/compute-score', methods=['POST'])
@jwt_required()
def compute_score():
    try:
        input_data = np.array(request.json['features']).reshape(1, -1)  # Ensure 2D input
        
        # 🎯 Make a prediction using the Random Forest model
        prediction = model.predict(input_data)[0]  # Get the first prediction
        
        # Convert model output into readable format
        risk_category = "Not Default" if prediction == 0 else "Default"
        
        return jsonify({"credit_risk": risk_category})
    except Exception as e:
        return jsonify({"error": str(e)}), 400

# 🌎 Run API Server
if __name__ == '__main__':
    app.run(debug=True)
