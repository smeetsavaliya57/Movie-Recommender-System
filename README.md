# 🎬 Movie Recommendation System

A Machine Learning-based Movie Recommendation System that recommends movies based on content similarity using **Content-Based Filtering** and **Cosine Similarity**.

🌐 **Live Demo:** [Try the Movie Recommendation System](https://movie-recommender-system-hkffgcykerxt39szrauaqu.streamlit.app/)

## 📌 Project Overview

This project recommends movies similar to a movie selected by the user. It analyzes movie-related information and uses similarity calculations to identify and suggest relevant movies.

The application is developed using Python and deployed using Streamlit Community Cloud.

## ✨ Features

- Search and select movies.
- Get movie recommendations based on content similarity.
- Uses Cosine Similarity to calculate movie similarity.
- **Genre-Based Filtering:** Filter recommendations by genres such as Action, Comedy, Drama, Romance, and more.
- **All Genres Option:** Get recommendations without restricting them to a particular genre.
- Displays recommended movie posters.
- Interactive web application built with Streamlit.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Pickle
- Requests
- Git & GitHub

## 🧠 Machine Learning Approach

**Content-Based Filtering**

The recommendation system suggests movies based on similarities in their content and features, including movie overview, genres, keywords, cast, and crew.

**Cosine Similarity**

Cosine Similarity measures the similarity between movie feature vectors and helps identify movies with similar content.

**Genre-Based Filtering**

The system filters similarity-ranked movie recommendations according to the genre selected by the user. Users can also select **All Genres** to receive unrestricted recommendations.

## 📂 Project Structure

```text
Movie-Recommender-System/
│
├── app.py
├── movies_dict.pkl
├── genres_dict.pkl
├── requirements.txt
└── README.md
```

The similarity matrix (`similarity.pkl`) is downloaded from Google Drive when the application starts.

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/smeetsavaliya57/Movie-Recommender-System.git
```

2. Navigate to the project folder:

```bash
cd Movie-Recommender-System
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the application:

```bash
streamlit run app.py
```

## 🌐 Live Application

Try the deployed application:

[Movie Recommendation System](https://movie-recommender-system-hkffgcykerxt39szrauaqu.streamlit.app/)

## 👨‍💻 Author

**Smeet Savaliya**

Computer Engineering Student | Aspiring AI/ML Engineer

GitHub: [@smeetsavaliya57](https://github.com/smeetsavaliya57)

---

⭐ If you find this project interesting, consider giving the repository a star!
