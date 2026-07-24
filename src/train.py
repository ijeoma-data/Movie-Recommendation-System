import os
import joblib
import pandas as pd

from surprise import Reader, Dataset, SVD
from surprise.model_selection import train_test_split


def train_model():

    # Load ratings data
    ratings = pd.read_csv("data/raw/ratings.csv")

    # Define rating scale
    reader = Reader(rating_scale=(0.5, 5.0))

    # Convert DataFrame to Surprise Dataset
    data = Dataset.load_from_df(
        ratings[["userId", "movieId", "rating"]],
        reader
    )

    # Split into train and test sets
    trainset, testset = train_test_split(
        data,
        test_size=0.2,
        random_state=42
    )

    # Train SVD model
    model = SVD()
    model.fit(trainset)

    # Create models folder if it doesn't exist
    os.makedirs("models", exist_ok=True)

    # Save trained model
    joblib.dump(model, "models/movie_recommender_model.pkl")

    print("✅ Model trained successfully!")
    print("✅ Model saved successfully!")

    return model, testset