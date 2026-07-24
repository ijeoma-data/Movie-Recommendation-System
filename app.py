import streamlit as st
import pandas as pd
import joblib

st.set_page_config(
    page_title="Movie Recommendation System",
    page_icon="🎬",
    layout="wide"
)
# Load model
model = joblib.load("models/movie_recommender_model.pkl")

# Load datasets
movies = pd.read_csv("data/raw/movies.csv")
ratings = pd.read_csv("data/raw/ratings.csv")
st.success("✅ Model and datasets loaded successfully!")
st.title("🎬 Movie Recommendation System")

st.write("Welcome to the Movie Recommendation System.")

user_id = st.number_input(
    "Enter User ID",
    min_value=1,
    max_value=610,
    value=1
)

if st.button("🎬 Recommend Movies"):

    # Movies already watched by the selected user
    watched_movies = ratings[ratings["userId"] == user_id]["movieId"].tolist()

    # Movies not yet watched
    unseen_movies = movies[~movies["movieId"].isin(watched_movies)]

    predictions = []

    # Predict ratings for unseen movies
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

    # Top 10 recommendations
    top_10 = recommendations.sort_values(
        by="Estimated Rating",
        ascending=False
    ).head(10)

    st.subheader("🎬 Top 10 Movie Recommendations")

    st.dataframe(
        top_10[["title", "genres", "Estimated Rating"]]
    )