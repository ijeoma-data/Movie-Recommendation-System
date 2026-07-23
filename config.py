"""
Configuration file for the Movie Recommendation System.
Contains file paths used throughout the project.
"""

from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent

# Data folders
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Models
MODEL_DIR = BASE_DIR / "models"
MODEL_FILE = MODEL_DIR / "movie_recommender_model.pkl"

# Outputs
OUTPUT_DIR = BASE_DIR / "outputs"
OUTPUT_FILE = OUTPUT_DIR / "top_10_movie_recommendations.csv"