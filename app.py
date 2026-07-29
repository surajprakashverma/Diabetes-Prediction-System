import os
import pickle
import numpy as np

from flask import Flask, render_template, request
from tensorflow.keras.models import load_model

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "diabetes_model.keras")
SCALER_PATH = os.path.join(BASE_DIR, "scaler.pkl")

model = None
scaler = None


def load_assets():
    global model, scaler

    if model is None:
        model = load_model(MODEL_PATH)

    if scaler is None:
        with open(SCALER_PATH, "rb") as file:
            scaler = pickle.load(file)

    return model, scaler


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    try:
        model, scaler = load_assets()

        pregnancies = float(request.form["Pregnancies"])
        glucose = float(request.form["Glucose"])
        blood_pressure = float(request.form["BloodPressure"])
        skin_thickness = float(request.form["SkinThickness"])
        insulin = float(request.form["Insulin"])
        bmi = float(request.form["BMI"])
        diabetes_pedigree = float(
            request.form["DiabetesPedigreeFunction"]
        )
        age = float(request.form["Age"])

        data = np.array([[
            pregnancies,
            glucose,
            blood_pressure,
            skin_thickness,
            insulin,
            bmi,
            diabetes_pedigree,
            age
        ]])

        data = scaler.transform(data)

        prediction = model.predict(data, verbose=0)

        probability = float(prediction[0][0])
        confidence = round(probability * 100, 2)

        if probability >= 0.5:
            result = "High Diabetes Risk"
            status = "danger"
            emoji = "⚠️"
            message = (
                "The model predicts a higher probability of diabetes."
            )
        else:
            result = "Low Diabetes Risk"
            status = "safe"
            emoji = "✅"
            message = (
                "The model predicts a lower probability of diabetes."
            )

        return render_template(
            "index.html",
            result=result,
            confidence=confidence,
            status=status,
            emoji=emoji,
            message=message,
            values=request.form
        )

    except Exception as e:
        return render_template(
            "index.html",
            error=str(e)
        )


if __name__ == "__main__":
    app.run(debug=True)