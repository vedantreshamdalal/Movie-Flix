import json
from pathlib import Path
from data_loader import DataLoader
from recommendation_model import MovieRecommender

class MovieRecommendationApp:
    def __init__(self, data_dir):
        self.data_loader = DataLoader(data_dir)
        self.recommender = MovieRecommender(n_components=10, n_neighbors=5)
        self.initialize()

    def initialize(self):
        print("Loading data...")
        movies, ratings, tags = self.data_loader.load_data()

        print("Creating feature matrix...")
        movie_features = self.data_loader.create_feature_matrix(movies, ratings, tags)

        print("Training recommendation model...")
        self.recommender.train(movie_features)

    def get_recommendation(self, movie_id, n_recommendations=5):
        return self.recommender.recommend(movie_id, n_recommendations)

    def get_top_movies(self, n=10):
        top = self.recommender.movie_data.nlargest(n, 'avg_rating')[['movieId', 'title', 'genres', 'avg_rating', 'rating_count']]
        return top.to_dict('records')

    def search_movie(self, query):
        df = self.recommender.movie_data
        results = df[df['title'].str.contains(query, case=False, na=False)][['movieId', 'title', 'genres', 'avg_rating']].head(10)
        return results.to_dict('records')

if __name__ == "__main__":
    data_dir = Path(__file__).parent
    app = MovieRecommendationApp(data_dir)

    recommendations = app.get_recommendation(movie_id=1, n_recommendations=5)
    print("\n=== Recommendations ===")
    print(json.dumps(recommendations, indent=2))

    top_movies = app.get_top_movies(5)
    print("\n=== Top Rated Movies ===")
    print(json.dumps(top_movies, indent=2))

    search_results = app.search_movie("Toy")
    print("\n=== Search Results for 'Toy' ===")
    print(json.dumps(search_results, indent=2))