from sklearn.metrics import accuracy_score, f1_score
import pandas as pd
from joblib import load

# Load trained model
model = load('model.joblib')
data = pd.read_csv('../data/student_data.csv')
X_test = data.drop('dropout', axis=1)
y_test = data['dropout']

y_pred = model.predict(X_test)
print("Accuracy:", accuracy_score(y_test, y_pred))
print("F1-Score:", f1_score(y_test, y_pred))
