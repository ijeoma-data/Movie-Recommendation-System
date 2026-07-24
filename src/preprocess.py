import pandas as pd

def load_data():
    """
    Load the MovieLens datasets.
    """

    movies = pd.read_csv("data/raw/movies.csv")
    ratings = pd.read_csv("data/raw/ratings.csv")

    return movies, ratings