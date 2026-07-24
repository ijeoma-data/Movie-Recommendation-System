import joblib

def load_model():
    """
    Load the trained recommendation model.
    """

    model = joblib.load("models/movie_recommender_model.pkl")

    return model