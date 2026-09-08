from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from pydantic import BaseModel

import joblib
import pandas as pd
import os


# ============================================================
# APP
# ============================================================

app = FastAPI(
    title="Life Expectancy Prediction",
    description="ML-based Life Expectancy Prediction System",
    version="1.0.0"
)


# ============================================================
# PATHS
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "model",
    "life_expectancy_model.pkl"
)


# ============================================================
# LOAD MODEL
# ============================================================

model_data = joblib.load(MODEL_PATH)

model = model_data["model"]
features = model_data["features"]


# ============================================================
# STATIC + TEMPLATES
# ============================================================

app.mount(
    "/static",
    StaticFiles(
        directory=os.path.join(BASE_DIR, "static")
    ),
    name="static"
)

templates = Jinja2Templates(
    directory=os.path.join(BASE_DIR, "templates")
)


# ============================================================
# INPUT SCHEMA
# ============================================================

class PredictionInput(BaseModel):

    country: int
    year: int
    status: int

    adult_mortality: float
    infant_deaths: float
    under_five_deaths: float

    alcohol: float
    percentage_expenditure: float
    hepatitis_b: float
    measles: float
    bmi: float

    polio: float
    total_expenditure: float
    diphtheria: float

    hiv_aids: float

    gdp: float
    population: float

    thinness_1_19_years: float
    thinness_5_9_years: float

    income_composition_of_resources: float
    schooling: float


# ============================================================
# HOME
# ============================================================

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    return templates.TemplateResponse(
        request,
        "index.html",
        {
            "request": request
        }
    )


# ============================================================
# PREDICT
# ============================================================

@app.post("/predict")
async def predict(data: PredictionInput):

    try:

        # ----------------------------------------------------
        # Feature Engineering
        # ----------------------------------------------------

        total_deaths = (
            data.infant_deaths +
            data.under_five_deaths
        )


        # ----------------------------------------------------
        # Create Input DataFrame
        # ----------------------------------------------------

        input_data = pd.DataFrame([{

            "Country": data.country,
            "Year": data.year,
            "Status": data.status,

            "Adult Mortality": data.adult_mortality,

            "infant deaths": data.infant_deaths,

            "Alcohol": data.alcohol,

            "percentage expenditure":
                data.percentage_expenditure,

            "Hepatitis B": data.hepatitis_b,

            "Measles": data.measles,

            "BMI": data.bmi,

            "Polio": data.polio,

            "Total expenditure":
                data.total_expenditure,

            "Diphtheria":
                data.diphtheria,

            "HIV/AIDS":
                data.hiv_aids,

            "GDP":
                data.gdp,

            "Population":
                data.population,

            "thinness  1-19 years":
                data.thinness_1_19_years,

            "thinness 5-9 years":
                data.thinness_5_9_years,

            "Income composition of resources":
                data.income_composition_of_resources,

            "Schooling":
                data.schooling,

            "Total_Deaths":
                total_deaths
        }])


        # ----------------------------------------------------
        # Match Training Feature Order
        # ----------------------------------------------------

        input_data = input_data[features]


        # ----------------------------------------------------
        # Prediction
        # ----------------------------------------------------

        prediction = model.predict(input_data)

        prediction = float(prediction[0])


        # ----------------------------------------------------
        # Response
        # ----------------------------------------------------

        return {
            "success": True,
            "predicted_life_expectancy": round(
                prediction,
                2
            )
        }


    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }


# ============================================================
# HEALTH CHECK
# ============================================================

@app.get("/health")
async def health():

    return {
        "status": "healthy",
        "model_loaded": True
    }