import joblib

model = joblib.load("risk_model.pkl")

prediction = model.predict([[30, 80000, 4]])

print(prediction)