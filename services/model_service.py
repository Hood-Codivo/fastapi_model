import joblib

model = joblib.load("risk_model.pkl")

MODEL_VERSION = "v1.0.0"

def get_model_info():
    return {
        "model_name": "risk_classifier",
        "version": MODEL_VERSION
    }

def preprocess_input(age: int, salary: float, experience: int):
    return [[age, salary, experience]]


def predict_risk(age: int, salary: float, experience: int):
    features = preprocess_input(age, salary, experience)
    prediction = model.predict(features)
    return prediction[0]