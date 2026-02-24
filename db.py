# import mysql.connector

# def get_db_connection():
#     connection = mysql.connector.connect(
#         host="localhost",
#         user="root",
#         password="your_password",
#         database="movie_night"
#     )
#     return connection

import sqlite3
import random

DB_NAME = "movie_night.db"

def get_db_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row  # rows behave like dicts
    return conn

def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            genre TEXT,
            watched BOOLEAN DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

def get_random_unwatched_movie():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM movies WHERE watched = 0")
    movies = cursor.fetchall()
    conn.close()
    if not movies:
        return None
    return dict(random.choice(movies))

# Initialize DB on first run
init_db()