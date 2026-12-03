
from fastapi import FastAPI
from pydantic import BaseModel, Field

from models.priority_model import calculate_priority

app = FastAPI(
    title="Cyclone Prevention API",
    description="API du moteur d'analyse des signalements",
    version="1.0.0"
)


class Report(BaseModel):
    damage_type: str
    people_affected: int = Field(ge=0)
    urgent_needs: int = Field(ge=0, le=1)
    road_blocked: int = Field(ge=0, le=1)


@app.get("/")
def home():
    return {
        "message": "Cyclone Prevention AI API is running!"
    }


@app.post("/analyze")
def analyze_report(report: Report):
    result = calculate_priority(report.model_dump())

    return {
        "message": "Analysis completed",
        "result": result
    }
