from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table, DateTime, Text
from sqlalchemy.orm import relationship
from .database import Base
from datetime import datetime

recipe_ingredients = Table(
    'recipe_ingredients',
    Base.metadata,
    Column('recipe_id', Integer, ForeignKey('recipes.id'), primary_key=True),
    Column('ingredient_id', Integer, ForeignKey('ingredients.id'), primary_key=True)
)

user_ingredients = Table(
    'user_ingredients',
    Base.metadata,
    Column('user_id', Integer, ForeignKey('users.id'), primary_key=True),
    Column('ingredient_id', Integer, ForeignKey('ingredients.id'), primary_key=True)
)

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
    age = Column(Integer, nullable=True)
    weight = Column(Float, nullable=True)
    height = Column(Float, nullable=True)
    diet_preference = Column(String, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    ingredients = relationship("Ingredient", secondary=user_ingredients, back_populates="users")
    recipes = relationship("Recipe", back_populates="creator")

class Ingredient(Base):
    __tablename__ = "ingredients"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    
    recipes = relationship("Recipe", secondary=recipe_ingredients, back_populates="ingredients")
    users = relationship("User", secondary=user_ingredients, back_populates="ingredients")

class Recipe(Base):
    __tablename__ = "recipes"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    instructions = Column(Text, nullable=False)
    calories = Column(Float, nullable=True)
    protein = Column(Float, nullable=True)
    carbs = Column(Float, nullable=True)
    fats = Column(Float, nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    creator_id = Column(Integer, ForeignKey("users.id"))
    creator = relationship("User", back_populates="recipes")
    ingredients = relationship("Ingredient", secondary=recipe_ingredients, back_populates="recipes")

class Meal(Base):
    __tablename__ = "meals"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    recipe_id = Column(Integer, ForeignKey("recipes.id"))
    meal_type = Column(String)  # breakfast, lunch, dinner, snack
    date = Column(DateTime, default=datetime.utcnow)
    
    user = relationship("User")
    recipe = relationship("Recipe")
