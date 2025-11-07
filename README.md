# NutriAI — AI Powered Diet Planner & Smart Meal Generator

NutriAI is a full-stack AI-driven nutrition assistant that helps users generate **personalized diet plans**, **healthy recipes**, and **meal suggestions** based on their goals, ingredients, and dietary preferences.

Built using **FastAPI**, **PostgreSQL**, **React (Vite)**, and **Groq LLMs**, NutriAI provides a clean API interface along with an interactive frontend for testing and real-world use.

---

##  Features

###  **AI-Powered**
- Personalized **7-day diet plans**
- Healthy recipes generated from available ingredients
- Macro & calorie breakdown
- Step-by-step cooking instructions

### **User System (JWT Auth)**
- Secure user registration
- Login (JWT authentication)
- Profile management (age, weight, height, diet type)

###  **Database (PostgreSQL + SQLAlchemy)**
- Users, Recipes, Ingredients, Meals
- User ingredient pantry
- Recipe-ingredient many-to-many mapping

### **Modern Frontend**
- Built with **React 18 + Vite**
- Clean, simple UI to test backend endpoints
- Axios-powered API interactions

---

## 🛠️ Tech Stack

### **Backend**
- FastAPI
- Python 3.10+
- PostgreSQL
- SQLAlchemy
- Alembic
- JWT (python-jose)
- Groq API (LLaMA 3.1)

### **Frontend**
- React 18
- Vite
- Axios
- TypeScript/JavaScript
