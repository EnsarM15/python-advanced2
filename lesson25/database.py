import sqlite3


from models import Movie, MovieCreate

def create_conn():
    connection = sqlite3.connect("movies.db")
    connection.row_factory = sqlite3.Row
    return connection

def create_table():
    conn = create_conn()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            director TEXT NOT NULL
           
        )
    ''')
    conn.commit()
    conn.close()

create_table()

def create_movie(movie: MovieCreate) -> int:
    conn = create_conn()
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO movies (title, director) VALUES (?, ?)
    ''',(movie.title, movie.director))
    conn.commit()
    movie_id = cursor.lastrowid
    conn.close()
    return movie_id

def read_movies():
    conn = create_conn()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM movies')
    rows = cursor.fetchall()
    conn.close()
    movies = [Movie(id=row['0'], title=row['1'], director=row['2']) for row in rows]
    return movies


def read_movie(movie_id: int):
    conn = create_conn()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM movies WHERE id = ?', (movie_id,))
    row = cursor.fetchone()
    conn.close()
    if row is None:
        return None
    return Movie(id=row['id'], title=row['title'], director=row['director'])
def update_movie(movie_id: int,movie: MovieCreate) -> bool:
    conn = create_conn()
    cursor = conn.cursor()

    cursor.execute('''
        UPDATE movies SET title = ?, director = ? WHERE id = ?''', (Movie.title, Movie.director, movie_id))
    conn.commit()
    updated= cursor.rowcount
    conn.close()
    return updated > 0


def delete_movie(movie_id: int) -> bool:
    conn = create_conn()
    cursor = conn.cursor()
    cursor.execute('DELETE FROM movies WHERE id = ?', (movie_id,))
    conn.commit()
    delete = cursor.rowcount
    conn.close()
    return delete > 0