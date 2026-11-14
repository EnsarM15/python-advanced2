from fastapi import FastAPI, HTTPException
from typing import List
import database
import models
from models import Movie, MovieCreate

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to the movies CRUD API!"}

@app.get("/movies/", response_model = List[Movie])
def read_movies():
    return database.read_movies()

@app.get("/movies/{movie_id}", response_model = Movie)
def read_movies(movie_id: int):
    movie = database.read_movie(movie_id)
    if movie is None:
       raise HTTPException(status_code=404, detail="Movie not found")
    return movie