from fastapi import FastAPI
from pydantic import BaseModel
from dietician import generate_diet_plan
from habit_tracker import habit_message

app = FastAPI(title="ShifAI - AI Gym Fitness Assistant")

class DietRequest(BaseModel):
    name: str
    age: int
    height_cm: float
    weight_kg: float
    goal: str

class HabitRequest(BaseModel):
    workouts_per_week: int
    missed_days: int

@app.get("/")
def home():
    return {"message": "Welcome to ShifAI - AI Gym Fitness Assistant"}

@app.post("/diet-plan")
def diet_plan(data: DietRequest):
    return generate_diet_plan(data)

@app.post("/habit-check")
def habit_check(data: HabitRequest):
    return habit_message(data.workouts_per_week, data.missed_days)

@app.get("/chat")
def chat(message: str):
    return {
        "user": message,
        "ShifAI_Buddy": "Stay strong! Consistency is the key to fitness success."
    }