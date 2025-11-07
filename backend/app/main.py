from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.ai.routes import router as ai_router

app = FastAPI(title="NutriAI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Change to your frontend domain later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {"message": "✅ NutriAI Backend Running!"}

# ✅ Include all /ai routes
app.include_router(ai_router, prefix="/ai", tags=["AI"])
