import pandas as pd

def recommend_movies(user_id, model, movies, ratings, n=10):
    """
    Generate movie recommendations for a given user.
    """

    # Movies already watched
    watched_movies = ratings[ratings["userId"] == user_id]["movieId"].tolist()

    # Movies not yet watched
    unseen_movies = movies[~movies["movieId"].isin(watched_movies)]

    predictions = []

    # Predict ratings
    for movie_id in unseen_movies["movieId"]:
        predicted_rating = model.predict(user_id, movie_id).est
        predictions.append((movie_id, predicted_rating))

    # Convert predictions to DataFrame
    predictions_df = pd.DataFrame(
        predictions,
        columns=["movieId", "Estimated Rating"]
    )

    # Merge with movie titles
    recommendations = predictions_df.merge(
        movies,
        on="movieId"
    )

    # Return Top N recommendations
    top_recommendations = recommendations.sort_values(
        by="Estimated Rating",
        ascending=False
    ).head(n)

    return top_recommendations