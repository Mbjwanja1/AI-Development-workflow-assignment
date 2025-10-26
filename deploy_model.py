import joblib

# Load trained model
model = joblib.load('model.joblib')

# Simulate new data
new_student = [[3.5, 0.8, 2]]  # grades, attendance, department
prediction = model.predict(new_student)

print("Dropout risk prediction:", "Yes" if prediction[0]==1 else "No")
