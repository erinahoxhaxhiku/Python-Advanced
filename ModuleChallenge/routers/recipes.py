
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, ConfigDict
from typing import Optional

from database import get_db
from models.recipe import Recipe
from models.category import Category

router = APIRouter(
    prefix="/recipes",
    tags=["Recipes"]
)


# Modeli për krijimin e recetës
class RecipeCreate(BaseModel):
    name: str
    description: Optional[str] = None
    ingredients: str
    instructions: str
    cuisine: str
    difficulty: str
    category_id: Optional[int] = None


# Modeli për përgjigjen
class RecipeResponse(RecipeCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)


# Shtimi i recetës
@router.post("/", response_model=RecipeResponse)
def create_recipe(
    data: RecipeCreate,
    db: Session = Depends(get_db)
):
    if data.category_id is not None:
        category = db.get(Category, data.category_id)

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )

    new_recipe = Recipe(**data.model_dump())

    db.add(new_recipe)
    db.commit()
    db.refresh(new_recipe)

    return new_recipe


# Shfaqja e të gjitha recetave
@router.get("/", response_model=list[RecipeResponse])
def get_recipes(
    category_id: Optional[int] = None,
    db: Session = Depends(get_db)
):
    query = db.query(Recipe)

    if category_id is not None:
        query = query.filter(
            Recipe.category_id == category_id
        )

    return query.all()


# Shfaqja e një recete sipas ID
@router.get("/{recipe_id}", response_model=RecipeResponse)
def get_recipe(
    recipe_id: int,
    db: Session = Depends(get_db)
):
    recipe = db.get(Recipe, recipe_id)

    if not recipe:
        raise HTTPException(
            status_code=404,
            detail="Recipe not found"
        )

    return recipe


# Përditësimi i recetës
@router.put("/{recipe_id}", response_model=RecipeResponse)
def update_recipe(
    recipe_id: int,
    data: RecipeCreate,
    db: Session = Depends(get_db)
):
    recipe = db.get(Recipe, recipe_id)

    if not recipe:
        raise HTTPException(
            status_code=404,
            detail="Recipe not found"
        )

    if data.category_id is not None:
        category = db.get(Category, data.category_id)

        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found"
            )

    for key, value in data.model_dump().items():
        setattr(recipe, key, value)

    db.commit()
    db.refresh(recipe)

    return recipe


# Fshirja e recetës
@router.delete("/{recipe_id}")
def delete_recipe(
    recipe_id: int,
    db: Session = Depends(get_db)
):
    recipe = db.get(Recipe, recipe_id)

    if not recipe:
        raise HTTPException(
            status_code=404,
            detail="Recipe not found"
        )

    db.delete(recipe)
    db.commit()

    return {
        "message": "Recipe deleted successfully"
    }
