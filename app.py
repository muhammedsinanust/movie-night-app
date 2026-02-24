from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
from db import get_db_connection, get_random_unwatched_movie

app = Flask(__name__)
CORS(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/movies', methods=['GET'])
def get_movies():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM movies")
    movies = cursor.fetchall()
    conn.close()
    return jsonify([dict(movie) for movie in movies])

@app.route('/movies', methods=['POST'])
def add_movie():
    data = request.get_json()
    title = data.get('title')
    genre = data.get('genre')
    if not title:
        return jsonify({'error': 'Title is required'}), 400

    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO movies (title, genre) VALUES (?, ?)",
        (title, genre)
    )
    conn.commit()
    conn.close()
    return jsonify({'message': 'Movie added successfully'}), 201

@app.route('/movies/<int:movie_id>/watched', methods=['PUT'])
def mark_watched(movie_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE movies SET watched = 1 WHERE id = ?", (movie_id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Movie marked as watched'})

@app.route('/movies/<int:movie_id>', methods=['DELETE'])
def delete_movie(movie_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM movies WHERE id = ?", (movie_id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Movie deleted successfully'})

@app.route('/random', methods=['GET'])
def random_movie():
    movie = get_random_unwatched_movie()
    if movie:
        return jsonify(movie)
    return jsonify({'message': 'No unwatched movies found'}), 404

if __name__ == '__main__':
    app.run(debug=True)