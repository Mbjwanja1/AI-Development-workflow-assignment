import pandas as pd
from sklearn.preprocessing import StandardScaler, LabelEncoder

# Load data
data = pd.read_csv('../data/student_data.csv')

# Handle missing values
data.fillna(data.mean(), inplace=True)

# Encode categorical variables
le = LabelEncoder()
data['department'] = le.fit_transform(data['department'])

# Normalize numerical features
scaler = StandardScaler()
data[['grades', 'attendance']] = scaler.fit_transform(data[['grades', 'attendance']])

print("Preprocessing complete!")
