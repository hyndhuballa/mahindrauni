from fastapi import FastAPI
from pipeline import run_pipeline

app = FastAPI()

@app.get("/")
def root():
    return {"message": "MedFusion Backend Running"}

@app.get("/api/insights")
def get_insights(disease: str):
    print("INSIGHTS ENDPOINT HIT")
    return run_pipeline(disease)