# Life Expectancy Prediction

A Machine Learning web application that predicts life expectancy using health, economic, and demographic indicators.

## Features

- Life expectancy prediction
- Machine Learning regression
- Random Forest model
- Model evaluation
- FastAPI backend
- Interactive web interface
- REST API prediction endpoint

## Machine Learning

The project compares:

- Linear Regression
- Lasso Regression
- Random Forest Regressor

Random Forest is optimized using GridSearchCV and 5-fold cross-validation.

## Feature Engineering

The project creates:

Total_Deaths = infant deaths + under-five deaths

The `under-five deaths` feature is then removed from the final training features.

## Project Structure

```text
life-expectancy-prediction/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── model/
│   └── life_expectancy_model.pkl
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── script.js
│   └── images/
│
└── ml/
    ├── life_expectancy_ML_Project.ipynb
    └── Life Expectancy Data.csv