from pydantic import BaseModel
from typing import List

class DietRequest(BaseModel):
    age: int
    weight: float
    height: float
    goal: str
    diet_type: str

class IngredientRequest(BaseModel):
    ingredients: List[str]
    max_calories: int
