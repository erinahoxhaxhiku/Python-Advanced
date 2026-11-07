
import sqlite3
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

DATABASE_URL = "sqlite:///./recipes.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()


# Tabela Category
class CategoryBase(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False, unique=True)

    recipes = relationship("RecipeBase", back_populates="category")


# Tabela Recipe
class RecipeBase(Base):
    __tablename__ = "recipes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    ingredients = Column(String, nullable=False)
    instructions = Column(String, nullable=False)
    cuisine = Column(String, nullable=False)
    difficulty = Column(String, nullable=False)

    category_id = Column(Integer, ForeignKey("categories.id"), nullable=True)

    category = relationship("CategoryBase", back_populates="recipes")


# Krijimi i databazes dhe tabelave
Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
