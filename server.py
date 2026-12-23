"""
Moviary - Movie Recommendation System Backend
Flask server that handles movie recommendations and poster fetching
"""

from flask import Flask, render_template, jsonify, request
import pickle
import pandas as pd
import requests
import os

app = Flask(__name__)

# Get the directory where the script is located
base_path = os.path.dirname(__file__)

# File paths
movies_path = os.path.join(base_path, 'movies.pkl')
similarity_path = os.path.join(base_path, 'similarity.pkl')

# Google Drive file ID for similarity.pkl
GDRIVE_FILE_ID = os.environ.get('GDRIVE_FILE_ID', '1s1CNLcCdvKUwF6vPAAJNcFxoUCOUAADs')

def download_similarity_matrix():
    """Download similarity.pkl from Google Drive if not present"""
    if os.path.exists(similarity_path):
        print("Similarity matrix found locally.")
        return True
    
    print("Similarity matrix not found. Downloading from Google Drive...")
    try:
        import gdown
        url = f'https://drive.google.com/uc?id={GDRIVE_FILE_ID}'
        gdown.download(url, similarity_path, quiet=False)
        print("Download complete!")
        return True
    except Exception as e:
        print(f"Error downloading similarity matrix: {e}")
        print("Please ensure GDRIVE_FILE_ID environment variable is set correctly.")
        return False

# Load movie data
print("Loading movie data...")
movies = pickle.load(open(movies_path, 'rb'))
movies_list = movies['title'].values.tolist()
print(f"Loaded {len(movies_list)} movies")

# Download and load similarity matrix
if download_similarity_matrix():
    print("Loading similarity matrix...")
    similarity = pickle.load(open(similarity_path, 'rb'))
    print("Similarity matrix loaded successfully")
else:
    print("WARNING: Similarity matrix not available. Recommendations will not work.")
    similarity = None

# TMDB API key
TMDB_API_KEY = '223bf7b40fa7b3579572ba4af9a38f4f'


def fetch_poster(movie_id):
    """Fetch movie poster from TMDB API"""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"
    try:
        response = requests.get(
            url, 
            params={"api_key": TMDB_API_KEY}, 
            timeout=5
        )
        response.raise_for_status()
        data = response.json()
        poster_path = data.get("poster_path")
        if poster_path:
            return "https://image.tmdb.org/t/p/w500" + poster_path
    except Exception as e:
        print(f"Error fetching poster for movie_id {movie_id}: {e}")
    
    return "https://via.placeholder.com/500x750?text=No+Poster"


def fetch_movie_details(movie_id):
    """Fetch additional movie details from TMDB API"""
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"
    try:
        response = requests.get(
            url, 
            params={"api_key": TMDB_API_KEY}, 
            timeout=5
        )
        response.raise_for_status()
        data = response.json()
        return {
            "poster": "https://image.tmdb.org/t/p/w500" + data.get("poster_path", "") if data.get("poster_path") else "https://via.placeholder.com/500x750?text=No+Poster",
            "rating": data.get("vote_average", 0),
            "release_date": data.get("release_date", "N/A"),
            "overview": data.get("overview", "No overview available"),
            "genres": [genre["name"] for genre in data.get("genres", [])]
        }
    except Exception as e:
        print(f"Error fetching details for movie_id {movie_id}: {e}")
    
    return {
        "poster": "https://via.placeholder.com/500x750?text=No+Poster",
        "rating": 0,
        "release_date": "N/A",
        "overview": "No overview available",
        "genres": []
    }


def get_recommendations(movie, num_recommendations=5):
    """Get movie recommendations based on similarity"""
    try:
        movie_index = movies[movies['title'] == movie].index[0]
        distances = similarity[movie_index]
        movies_indices = sorted(
            list(enumerate(distances)), 
            reverse=True, 
            key=lambda x: x[1]
        )[1:num_recommendations + 1]
        
        recommendations = []
        for i in movies_indices:
            movie_id = movies.iloc[i[0]].movie_id
            title = movies.iloc[i[0]].title
            details = fetch_movie_details(movie_id)
            recommendations.append({
                "title": title,
                "movie_id": int(movie_id),
                **details
            })
        
        return recommendations
    except Exception as e:
        print(f"Error getting recommendations: {e}")
        return []


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/api/movies')
def get_movies():
    """Return list of all movie titles"""
    return jsonify({"movies": movies_list})


@app.route('/api/recommend', methods=['POST'])
def recommend():
    """Get recommendations for a selected movie"""
    data = request.get_json()
    movie = data.get('movie')
    
    if not movie:
        return jsonify({"error": "No movie provided"}), 400
    
    if movie not in movies_list:
        return jsonify({"error": "Movie not found"}), 404
    
    recommendations = get_recommendations(movie)
    return jsonify({"recommendations": recommendations})


@app.route('/api/movie/<path:title>')
def get_movie_by_title(title):
    """Get details for a specific movie by title"""
    try:
        movie_data = movies[movies['title'] == title]
        if movie_data.empty:
            return jsonify({"error": "Movie not found"}), 404
        
        movie_id = movie_data.iloc[0].movie_id
        details = fetch_movie_details(movie_id)
        return jsonify({
            "title": title,
            "movie_id": int(movie_id),
            **details
        })
    except Exception as e:
        print(f"Error fetching movie {title}: {e}")
        return jsonify({"error": "Failed to fetch movie details"}), 500


@app.route('/api/random')
def random_movies():
    """Get random movies for the landing page"""
    import random
    random_sample = random.sample(movies_list, min(12, len(movies_list)))
    
    random_movies_data = []
    for title in random_sample:
        try:
            movie_id = movies[movies['title'] == title].iloc[0].movie_id
            details = fetch_movie_details(movie_id)
            random_movies_data.append({
                "title": title,
                "movie_id": int(movie_id),
                **details
            })
        except Exception as e:
            print(f"Error fetching random movie {title}: {e}")
    
    return jsonify({"movies": random_movies_data})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
