from sklearn.tree import DecisionTreeClassifier
import joblib

# training data 
X = [
    [25, 60000, 3],
    [20, 30000, 1],
    [35, 120000, 5],
    [22, 25000, 0],
    [28, 70000, 2]
]

# labels
y = ["Low Risk", "High Risk", "Low Risk", "High Risk", "Low Risk"]

model = DecisionTreeClassifier()
model.fit(X, y)

# save the model
joblib.dump(model, "risk_model.pkl")
print("Model trained and saved as risk_model.pkl")