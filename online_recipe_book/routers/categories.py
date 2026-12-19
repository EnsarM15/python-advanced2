import sqlite3
from typing import List
from stramlit import status
from ..models.category import Category, CategoryCreate
from database import get_bd_conn
from fastapi import APIRouter, HTTPException

router = APIRouter()


@router.get("/categories/", response_model=List[Category])
def get_categories():
    conn = get_bd_conn()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM categories")
    categories = cursor.fetchall()
    conn.close()
    return [{"id": category[0], "name": category[1]} for category in categories]


@router.post("/categories/", response_model=Category)
def create_category(category: CategoryCreate):
    conn = get_bd_conn()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO categories (name) VALUES (?)", (category.name,))
        conn.commit()
        category_id = cursor.lastrowid
        return Category(id=category_id, name=category.name)
    except sqlite3.IntegrityError:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"Category '{category.name}' already exists."
        )
    except Exception as e:
        conn.close()
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"error:{e}"
        )

    finally:
        conn.close()


@router.put("/categories/{category_id}", response_model=Category)
def update_category(category_id: int, category: CategoryCreate):
    conn = get_bd_conn()
    cursor = conn.cursor()
    cursor.execute("UPDATE categories SET name = ? WHERE id = ?", (category.name, category_id))

    updated_rows = cursor.rowcount


    if updated_rows == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
    conn.commit()
    conn.close()
    return Category(id=category_id, name=category.name)


@router.delete("/categories/{category_id}", response_model=dict)
def delete_category(category_id: int):
    conn = get_bd_conn()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM categories WHERE id = ?", (category_id, ))
    conn.commit()
    deleted_rows = cursor.rowcount
    conn.close()

    if deleted_rows == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
    return {"detail": "Category deleted"}




