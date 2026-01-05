# Student Performance & Risk Prediction System

## Project Overview
This project aims to identify academically at-risk students using Machine Learning.
By analyzing academic performance and engagement-related factors, the system predicts
whether a student is safe or at risk and helps in early intervention.

---

## Dataset Description
The dataset contains the following features:

- Attendance (%)
- Assignment Score
- Quiz Score
- Exam Score
- Login Frequency (per week)
- Study Hours (per week)
- Overall Score (engineered feature)

Target Variable:
- Risk (0 = Safe, 1 = At Risk)

---

## Methodology
1. Data loading and preprocessing
2. Exploratory Data Analysis (EDA)
3. Feature Engineering (Overall Score)
4. Model training and evaluation
5. Feature importance analysis
6. Model deployment using Flask API

---

## Machine Learning Models Used
- Logistic Regression (baseline model)
- Random Forest Classifier (final selected model)
- Gradient Boosting Classifier (comparison)

Random Forest was selected due to better performance and interpretability.

---

## Evaluation Metrics
The models were evaluated using:
- Accuracy
- Precision
- Recall
- F1 Score

F1-score was prioritized as it balances precision and recall, especially for
imbalanced datasets.

---

## Feature Importance
Feature importance analysis showed that:
- Exam Score
- Overall Score
- Attendance

were the most influential factors in predicting student risk.

---

## API Details
A Flask-based REST API was developed for prediction.

### Endpoints
- GET `/`  
  Returns API status message

- POST `/predict`  
  Accepts student data in JSON format and returns risk prediction

### Sample Input
```json
{
  "attendance": 60,
  "assignment_score": 55,
  "quiz_score": 50,
  "exam_score": 58,
  "login_freq": 2,
  "study_hours": 4,
  "overall_score": 54
}
Sample Output
{
  "risk_flag": 1,
  "risk_probability": 0.78,
  "risk_level": "High"
}


Technologies Used

Python

Pandas, NumPy

Scikit-learn

Flask

Matplotlib, Seaborn