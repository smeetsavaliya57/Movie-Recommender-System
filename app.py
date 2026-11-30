import streamlit as st
import pickle
import pandas as pd
import requests
import os
import gdown

def fetch_poster(movie_id):
    response = requests.get("https://api.themoviedb.org/3/movie/{}?api_key=7cec1270baad8142a13d68ed0ee2223e&language=en-US".format(movie_id))
    data = response.json()
    return "https://image.tmdb.org/t/p/w500" + data['poster_path']

def recommend(movie,selected_genre):
    movie_index = movies[movies['title'] == movie].index[0]
    distance = similarity[movie_index]
    movie_list = sorted(list(enumerate(distance)), key=lambda x: x[1], reverse=True)[1:]
    recommended_movie = []
    recommended_movie_posters = []

    for i in movie_list:
        movie_id = movies['movie_id'].iloc[i[0]]
        genres = genres_dict[movie_id]

        if(selected_genre == "All Genres" or selected_genre in genres):
            recommended_movie.append(movies['title'].iloc[i[0]])
            recommended_movie_posters.append(fetch_poster(movie_id))

        if len(recommended_movie) == 5:
            break
    return recommended_movie,recommended_movie_posters

movie_dict = pickle.load(open("movies_dict.pkl", "rb"))
movies = pd.DataFrame(movie_dict)

genres_dict = pickle.load(open("genres_dict.pkl", "rb"))

all_genres = sorted(set(
    genre
    for genres in genres_dict.values()
    for genre in genres
))

# Download similarity.pkl from Google Drive
if not os.path.exists("similarity.pkl"):
    gdown.download(
        id="1Ycoy5t9adyK6tw3ga3VtebyFJe56YcKq",
        output="similarity.pkl",
        quiet=False
    )

# Load similarity matrix
with open("similarity.pkl", "rb") as file:
    similarity = pickle.load(file)

st.title('Movie Recommender System')

selected_movie = st.selectbox(
    "Search for your favourite movie..",
    movies['title'].values,
    index=None,
    placeholder="Enter movie name...",
)

selected_genre = st.selectbox(
    "Select Genre",
    ["All Genres"] + all_genres,
    placeholder="Enter genre...",
)

if st.button("Recommend"):
    (names,posters) = recommend(selected_movie,selected_genre)

    col1, col2, col3 , col4 , col5  = st.columns(5)

    with col1:
        st.text(names[0])
        st.image(posters[0])

    with col2:
        st.text(names[1])
        st.image(posters[1])

    with col3:
        st.text(names[2])
        st.image(posters[2])

    with col4:
        st.text(names[3])
        st.image(posters[3])

    with col5   :
        st.text(names[4])
        st.image(posters[4])