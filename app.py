from flask import Flask, request, jsonify
import pickle
import numpy as np
import os

app = Flask(__name__)

# Get base directory of app.py
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Correct model path
MODEL_PATH = os.path.join(BASE_DIR, "model", "student_risk_model.pkl")

# Load model
with open(MODEL_PATH, "rb") as file:
    model = pickle.load(file)

@app.route("/")
def home():
    return "Student Risk Prediction API is running"

@app.route("/predict", methods=["POST"])
def predict():
    data = request.get_json()

    features = np.array([[
        data["attendance"],
        data["assignment_score"],
        data["quiz_score"],
        data["exam_score"],
        data["login_freq"],
        data["study_hours"],
        data["overall_score"]
    ]])

    prediction = model.predict(features)[0]
    probability = model.predict_proba(features)[0][1]

    return jsonify({
        "risk_flag": int(prediction),
        "risk_probability": round(float(probability), 2),
        "risk_level": "High" if probability > 0.7 else "Medium" if probability > 0.4 else "Low"
    })

if __name__ == "__main__":
    app.run(debug=False, use_reloader=False)