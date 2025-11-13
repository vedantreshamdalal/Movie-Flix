from flask import Flask, jsonify, request
from flask_cors import CORS
from pathlib import Path
from app import MovieRecommendationApp

# -------------------------------
# Flask App Setup
# -------------------------------
app = Flask(__name__)
CORS(app)  # allow frontend on another port (e.g., Streamlit on 8501)

# -------------------------------
# Initialize Recommendation Engine Once
# -------------------------------
try:
    data_dir = Path(__file__).parent
    recommendation_app = MovieRecommendationApp(data_dir)
    print("✅ MovieRecommendationApp initialized successfully.")
except Exception as e:
    print(f"❌ Failed to initialize MovieRecommendationApp: {e}")
    recommendation_app = None


# -------------------------------
# API ROUTES
# -------------------------------
@app.route("/api/health", methods=["GET"])
def health():
    """Simple health check endpoint."""
    return jsonify({"status": "ok"}), 200


@app.route("/api/top-movies", methods=["GET"])
def top_movies():
    """Return top N movies."""
    if recommendation_app is None:
        return jsonify({"error": "Recommendation system not initialized"}), 500

    n = request.args.get("n", 10, type=int)
    try:
        result = recommendation_app.get_top_movies(n)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/recommend/<int:movie_id>", methods=["GET"])
def recommend(movie_id):
    """Return N recommended movies for a given movie_id."""
    if recommendation_app is None:
        return jsonify({"error": "Recommendation system not initialized"}), 500

    n = request.args.get("n", 5, type=int)
    try:
        result = recommendation_app.get_recommendation(movie_id, n)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/api/search", methods=["GET"])
def search():
    """Search movies by query."""
    if recommendation_app is None:
        return jsonify({"error": "Recommendation system not initialized"}), 500

    q = request.args.get("q", "", type=str)
    if not q:
        return jsonify({"error": "Query parameter 'q' required"}), 400

    try:
        result = recommendation_app.search_movie(q)
        return jsonify(result), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500


# -------------------------------
# MAIN ENTRY POINT
# -------------------------------
if __name__ == "__main__":
    # host=127.0.0.1 so only accessible locally
    # port=5000 so Streamlit (on 8501) can connect easily
    app.run(host="127.0.0.1", port=8000, debug=False)
