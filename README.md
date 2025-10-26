Part 1: Short Answer Questions
1. Problem Definition (6 points)
Hypothetical AI Problem: Predicting student dropout rates in a university.

Objectives:
Identify at-risk students early
Provide targeted academic support.
Reduce overall dropout rates.

Stakeholders:
University administration.
Academic advisors/counselors.
Key Performance Indicator (KPI):

Dropout prediction accuracy: Percentage of at-risk students correctly identified before they drop out.

2. Data Collection & Preprocessing (8 points)
Data Sources:
Student academic records (grades, attendance).
Student engagement data (learning management system activity, extracurricular participation).

Potential Bias:
Socioeconomic bias: Data may underrepresent students from low-income backgrounds, leading to unfair predictions.

Preprocessing Steps:
Handling missing data – e.g., impute missing attendance records with the average or median.
Normalization – scale features like grades and engagement hours to a common range.
Encoding categorical variables – e.g., convert “department” or “program” into numerical codes for model input.

3. Model Development (8 points)
Chosen Model: Random Forest

Justification: Works well with tabular data, handles missing values, reduces overfitting via ensemble learning.

Data Split:
Training: 70%
Validation: 15%
Testing: 15%

Hyperparameters to Tune:
Number of trees (n_estimators) – affects model stability and accuracy.
Maximum depth (max_depth) – controls overfitting and model complexity.

4. Evaluation & Deployment (8 points)
Evaluation Metrics:
Accuracy: Measures overall correctness of predictions.
F1-Score: Balances precision and recall for identifying at-risk students.

Concept Drift:
When the patterns in incoming student data change over time, affecting prediction accuracy.
Monitoring: Track model performance over new semesters and retrain if performance drops.

Technical Challenge:
Scalability: Handling large volumes of student data in real time may require cloud-based solutions.

Part 2: Case Study Application (40 points)
Problem Scope (5 points)

Problem: Predict patient readmission risk within 30 days of discharge.

Objectives: Reduce readmissions, improve patient care, optimize resource allocation.

Stakeholders: Hospital administration, physicians, patients.

Data Strategy (10 points)

Data Sources:

Electronic Health Records (EHR)

Patient demographics and lifestyle surveys

Ethical Concerns:

Patient privacy and data security.

Bias in historical readmission records affecting vulnerable populations.

Preprocessing Pipeline:

Handle missing lab results (imputation).

Normalize numeric features (age, lab values).

Encode categorical features (diagnosis codes, gender).

Feature engineering: create “risk scores” from prior admissions and comorbidities.

Model Development (10 points)

Chosen Model: Gradient Boosting Classifier

Justification: Handles tabular data well, captures complex interactions, robust to overfitting with proper tuning.

Hypothetical Confusion Matrix:

	Predicted Readmit	Predicted No Readmit
Actual Readmit	40	10
Actual No Readmit	15	135

Metrics:

Precision: 40 / (40 + 15) = 0.727

Recall: 40 / (40 + 10) = 0.8

Deployment (10 points)

Integration Steps:

Containerize the model using Docker.

Deploy via REST API to hospital management system.

Set up logging for predictions and alerts.

Compliance with Healthcare Regulations:

Encrypt data at rest and in transit.

Implement access control and auditing per HIPAA guidelines.

Optimization (5 points):

Use regularization techniques (e.g., max depth, learning rate) and cross-validation to prevent overfitting.

Part 3: Critical Thinking (20 points)
Ethics & Bias (10 points)

Impact of biased training data: Certain groups (e.g., older patients or minorities) may receive inaccurate risk scores, leading to unequal care.

Mitigation strategy: Use balanced datasets, fairness-aware algorithms, and monitor predictions across demographic groups.

Trade-offs (10 points)

Interpretability vs Accuracy: Simpler models (logistic regression) are easier to explain but may be less accurate than Gradient Boosting or Neural Networks.

Limited computational resources: May require choosing lighter models or reducing feature dimensionality to deploy efficiently.

Part 4: Reflection & Workflow Diagram (10 points)

Reflection (5 points):

Most challenging part: Handling ethical concerns and potential bias in data.

Improvement with more resources: Collect more diverse datasets, implement real-time monitoring dashboards.
