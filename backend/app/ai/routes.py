from fastapi import APIRouter
from app.schemas.ai import DietRequest, IngredientRequest
from .groq_service import call_groq

router = APIRouter()

@router.post("/diet-plan")
def diet_plan(data: DietRequest):
    prompt = f"""
    Create a detailed 7-day personalized diet plan.

    Age: {data.age}
    Weight: {data.weight}
    Height: {data.height}
    Goal: {data.goal}
    Diet Preference: {data.diet_type}

    Include:
    - Daily calorie target
    - Breakfast, Lunch, Dinner, Snack
    - Macros for each meal
    - Simple cooking steps
    """
    output = call_groq(prompt)
    return {"diet_plan": output}

@router.post("/recipes")
def recipes(req: IngredientRequest):
    prompt = f"""
    User has: {', '.join(req.ingredients)}

    Create 3 healthy recipes under {req.max_calories} calories.
    For each recipe include:
    - Name
    - Ingredients
    - Steps
    - Estimated calories
    - Macros
    """
    output = call_groq(prompt)
    return {"recipes": output}
