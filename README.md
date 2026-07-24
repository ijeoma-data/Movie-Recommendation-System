# 🎬 Movie Recommendation System using Collaborative Filtering (SVD)

> A personalized movie recommendation system built using **Collaborative Filtering (SVD)** on the **MovieLens Latest Small Dataset**, capable of predicting user preferences and recommending unseen movies with high accuracy.

---

# 🚀 Live Demo

Try the Movie Recommendation System here:

🌐 https://movie-recommendation-system-ijeoma.streamlit.app/

---

# 📌 Overview

Choosing what movie to watch can be overwhelming with thousands of available options. This project solves that problem by building a **personalized movie recommendation engine** that predicts how much a user will enjoy a movie based on historical ratings.

The recommendation system uses **Collaborative Filtering** with the **Singular Value Decomposition (SVD)** algorithm from the **Scikit-Surprise** library.

This project demonstrates an end-to-end Machine Learning workflow including:

- Data Understanding
- Exploratory Data Analysis (EDA)
- Data Preprocessing
- Model Building
- Model Evaluation
- Recommendation Generation
- Model Persistence
- Project Packaging

---

# 🎯 Project Objectives

✔ Build a personalized movie recommendation engine.

✔ Learn Collaborative Filtering using Matrix Factorization.

✔ Predict ratings for movies users have not watched.

✔ Recommend the Top 10 unseen movies.

✔ Save and reload the trained model for future predictions.

---

# 📊 Dataset Information

### Dataset

**MovieLens Latest Small Dataset**

Dataset Statistics:

| Item | Count |
|------|------:|
| Users | 610 |
| Movies | 9,742 |
| Ratings | 100,836 |

Files used:

- movies.csv
- ratings.csv

---

# 🛠 Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Scikit-Surprise
- Joblib
- Streamlit
- Jupyter Notebook
- VS Code
- Git
- GitHub

---

# 🏗 Project Structure

```text
Movie-Recommendation-System/
│
├── data/
│   ├── raw/
│   │   ├── movies.csv
│   │   └── ratings.csv
│   └── processed/
│
├── models/
│   └── movie_recommender_model.pkl
│
├── notebooks/
│   └── Movie_Recommendation_System.ipynb
│
├── outputs/
│   └── top_10_movie_recommendations.csv
│
├── src/
│   ├── preprocess.py
│   ├── train.py
│   ├── recommend.py
│   ├── evaluate.py
│   └── utils.py
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
└── LICENSE
```

---

# 🔄 Machine Learning Workflow

## Phase 1 — Data Understanding

- Loaded the MovieLens dataset
- Inspected dataset structure
- Checked for missing values
- Explored movie and rating information

---

## Phase 2 — Exploratory Data Analysis (EDA)

- Explored rating distribution
- Analyzed rating frequencies
- Built the User-Item Matrix
- Calculated dataset sparsity

---

## Phase 3 — Data Preprocessing

- Cleaned datasets
- Prepared ratings data
- Built the User-Item Matrix
- Verified matrix dimensions
- Calculated sparsity (98.30%)

---

## Phase 4 — Model Building

Algorithm Used:

**Singular Value Decomposition (SVD)**

The model learns hidden relationships between users and movies to predict ratings for unseen movies.

---

## Phase 5 — Recommendation Generation

The trained model predicts ratings for movies a user has not watched.

Recommendation steps:

- Identify unseen movies
- Predict ratings
- Sort predictions
- Return the Top 10 highest-rated movies

---

## Phase 6 — Model Persistence

The trained recommendation model was saved using **Joblib** and successfully reloaded without retraining.

This enables future predictions using the saved model.

---

## Phase 7 — Project Finalization

- Exported generated recommendations to CSV
- Verified exported recommendations
- Organized project folders
- Prepared the project for GitHub and deployment

---

# 📈 Model Performance

| Metric | Score |
|--------|-------:|
| RMSE | **0.8795** |
| MAE | **0.6760** |

The relatively low RMSE and MAE values indicate that the recommendation model predicts user ratings with good accuracy.

---

# 🏆 Results

The recommendation system successfully generated personalized movie recommendations for unseen movies.

---

# 🌍 Deployment

The application has been deployed using **Streamlit Community Cloud** and is publicly accessible.

Live Application:

https://movie-recommendation-system-ijeoma.streamlit.app/
---

### Sample Top Recommendations

- The Shawshank Redemption (1994)
- Dr. Strangelove or: How I Learned to Stop Worrying and Love the Bomb (1964)
- The Philadelphia Story (1940)
- Singin' in the Rain (1952)
- My Fair Lady (1964)
- Lawrence of Arabia (1962)
- Cinema Paradiso (1989)
- Glory (1989)
- Cool Hand Luke (1967)

The trained model was successfully saved, reloaded, and reused without retraining.

---

# 📈 Sample Prediction

```text
User ID: 1
Movie ID: 318
Estimated Rating: 5.00
```

---

# 🚀 Future Improvements

This project can be extended by implementing:

- Precision@K Evaluation
- Recall@K Evaluation
- NDCG
- MAP
- Hybrid Recommendation System
- Compare SVD with KNNBasic and NMF
- Docker Deployment
- Azure/AWS Deployment

---

# 💡 Key Skills Demonstrated

- Data Cleaning
- Exploratory Data Analysis
- Feature Engineering
- Collaborative Filtering
- Matrix Factorization
- Machine Learning
- Model Evaluation
- Model Persistence
- Python Programming
- Git & GitHub

---

# ✨ Project Highlights

- Modular production-ready project structure
- Interactive Streamlit web application
- Collaborative Filtering using SVD
- Model persistence with Joblib
- Personalized movie recommendations
- GitHub version control
- Live cloud deployment

---

# 👩‍💻 Author

## Ijeoma Okeke

**Data Analyst | Machine Learning Enthusiast | Biology Educator**

📍 Nigeria

### Connect with me

- **GitHub:** https://github.com/ijeoma-data
- **LinkedIn:** https://www.linkedin.com/in/ijeoma-okeke-53123829b

---

# 📄 License

This project is licensed under the MIT License.

---

⭐ If you found this project interesting, consider giving it a star!
