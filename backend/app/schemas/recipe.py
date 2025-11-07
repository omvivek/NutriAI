from pydantic import BaseModel
from typing import List, Optional

# Ingredient info
class IngredientBase(BaseModel):
    id: Optional[int]
    name: str

    class Config:
        orm_mode = True

# Recipe request (create)
class RecipeCreate(BaseModel):
    name: str
    instructions: str
    calories: Optional[float]
    protein: Optional[float]
    carbs: Optional[float]
    fats: Optional[float]
    ingredient_ids: List[int] = []

# Recipe response (returning data)
class RecipeResponse(BaseModel):
    id: int
    name: str
    instructions: str
    calories: Optional[float]
    protein: Optional[float]
    carbs: Optional[float]
    fats: Optional[float]
    ingredients: List[IngredientBase] = []

    class Config:
        orm_mode = True

# Meal info (optional, if you want to return meals)
class MealResponse(BaseModel):
    id: int
    meal_type: str
    recipe: RecipeResponse

    class Config:
        orm_mode = True
