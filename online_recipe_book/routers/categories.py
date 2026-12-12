import sqlite3
from typing import List
from streamlit import Status
from models.category import Category, CategoryCreate
from database import get_bd_conn
from fastapi import APIRouter, HTTPException

router = APIRouter

@router.get("/categories", response_model=List[Category])
def


