# Toyota Price Prediction in Kazakhstan

## Project Overview

This project predicts Toyota car listing prices in Kazakhstan
using machine learning and data collected from Kolesa.kz.

## Dataset

- Raw dataset: 12,240 listings
- Cleaned dataset: 7,223 listings
- Data collected in 2026

## Project Workflow

1. Web Scraping
2. Data Cleaning
3. Feature Engineering
4. Exploratory Data Analysis
5. Hypothesis Testing
6. Machine Learning
7. Hyperparameter Tuning
8. Streamlit Deployment

## Machine Learning Models

- Median Baseline
- Ridge Regression
- Random Forest
- XGBoost

## Cross-Validation Results

| Model | MAE (KZT) | R² |
|---|---:|---:|
| XGBoost | 1,568,977 | 0.937 |
| Random Forest | 1,575,541 | 0.938 |
| Ridge Regression | 1,740,784 | 0.925 |
| Baseline | 6,930,525 | -0.087 |

After hyperparameter tuning, XGBoost achieved a
cross-validation MAE of 1,533,992 KZT.

## Technologies

- Python
- Pandas
- NumPy
- BeautifulSoup
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- Joblib
- Streamlit

## Run the Application

Install dependencies:

    pip install -r requirements.txt

Run Streamlit:

    streamlit run app.py

## Limitations

The model predicts estimated listing prices,
not guaranteed final transaction prices.