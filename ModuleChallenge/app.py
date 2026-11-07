
from fastapi import FastAPI

from database import engine, Base
from models import Category, Recipe

from routers.categories import router as category_router
from routers.recipes import router as recipe_router


# Krijimi i tabelave ne databaze
Base.metadata.create_all(bind=engine)


# Krijimi i aplikacionit
app = FastAPI(
    title="Online Recipe Book",
    description="Application for managing recipes and categories",
    version="1.0.0"
)


# Regjistrimi i router-ave
app.include_router(category_router)
app.include_router(recipe_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to Online Recipe Book"
    }


@app.get("/health")
def health():
    return {
        "status": "OK"
    }
