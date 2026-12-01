from urllib import response
import streamlit as st
import pickle
import pandas as pd
import requests
import os
import gdown

TMDB_API_KEY = st.secrets["TMDB_API_KEY"]

def fetch_poster(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    response = requests.get(
        url,
        params={
            "api_key": TMDB_API_KEY,
            "language": "en-US"
        },
        timeout=15
    )

    if response.status_code != 200:
        print("TMDB Error:", response.status_code, response.text[:300])
        return None

    data = response.json()

    poster_path = data.get('poster_path')

    if not poster_path:
        print("TMDB response missing poster_path:")
        print("Status code:", response.status_code)
        print("Response:", data)
        return None

    return "https://image.tmdb.org/t/p/w500" + poster_path
def fetch_movie_details(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}"

    response = requests.get(
        url,
        params={
            "api_key": TMDB_API_KEY,
            "language": "en-US"
        }
    )

    data = response.json()

    return data

def fetch_movie_credits(movie_id):

    url = f"https://api.themoviedb.org/3/movie/{movie_id}/credits"

    response = requests.get(
        url,
        params={
            "api_key": TMDB_API_KEY,
            "language": "en-US"
        }
    )

    response.raise_for_status()

    return response.json()

def recommend(movie,selected_genre):
    movie_index = movies[movies['title'] == movie].index[0]
    distance = similarity[movie_index]
    movie_list = sorted(list(enumerate(distance)), key=lambda x: x[1], reverse=True)[1:]
    recommended_movie = []
    recommended_movie_posters = []
    recommended_movie_id = []

    for i in movie_list:
        movie_id = movies['movie_id'].iloc[i[0]]
        genres = genres_dict[movie_id]

        if(selected_genre == "All Genres" or selected_genre in genres):
            recommended_movie.append(movies['title'].iloc[i[0]])
            recommended_movie_posters.append(fetch_poster(movie_id))
            recommended_movie_id.append(movie_id)

        if len(recommended_movie) == 5:
            break
    return recommended_movie,recommended_movie_posters,recommended_movie_id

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

if "recommendations" not in st.session_state:
    st.session_state.recommendations = None

if "selected_movie_id" not in st.session_state:
    st.session_state.selected_movie_id = None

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
    st.session_state.recommendations = recommend(selected_movie,selected_genre)
    st.session_state.selected_movie_id = None

if st.session_state.recommendations is not None:

    names,posters,movie_ids = st.session_state.recommendations

    col1, col2, col3 , col4 , col5  = st.columns(5)

    with col1:
        st.text(names[0])

        if posters[0]:
            st.image(posters[0])
        else:
            st.write("Poster not available")

        if st.button("More Info", key=f"info_{movie_ids[0]}"):
            st.session_state.selected_movie_id = movie_ids[0]

    with col2:
        st.text(names[1])

        if posters[1]:
            st.image(posters[1])
        else:
            st.write("Poster not available")

        if st.button("More Info", key=f"info_{movie_ids[1]}"):
            st.session_state.selected_movie_id = movie_ids[1]
    with col3:
        st.text(names[2])

        if posters[2]:
            st.image(posters[2])
        else:
            st.write("Poster not available")

        if st.button("More Info", key=f"info_{movie_ids[2]}"):
            st.session_state.selected_movie_id = movie_ids[2]

    with col4:
        st.text(names[3])

        if posters[3]:
            st.image(posters[3])
        else:
            st.write("Poster not available")

        if st.button("More Info", key=f"info_{movie_ids[3]}"):
            st.session_state.selected_movie_id = movie_ids[3]

    with col5:
        st.text(names[4])

        if posters[4]:
            st.image(posters[4])
        else:
            st.write("Poster not available")

        if st.button("More Info", key=f"info_{movie_ids[4]}"):
            st.session_state.selected_movie_id = movie_ids[4]
if st.session_state.selected_movie_id is not None:

    movie_details = fetch_movie_details(
        st.session_state.selected_movie_id
    )

    poster = fetch_poster(st.session_state.selected_movie_id)

    credits = fetch_movie_credits(
        st.session_state.selected_movie_id
    )

    # Get director
    director = [
        person['name']
        for person in credits['crew']
        if person['job'] == 'Director'
    ]

    # Get top 5 cast members
    cast = [
        person['name']
        for person in credits['cast'][:5]
    ]

    col1, col2 = st.columns([1.3, 2])

    with col1:
        st.write('')
        st.write('')

        if poster:
            st.image(poster)
        else:
            st.write("Poster not available")

    with col2:
        st.title(movie_details['title'])

        st.write("**Release Date:**", movie_details['release_date'])
        st.write("**Runtime:**", movie_details['runtime'], "minutes")
        st.write("**Rating:** ⭐", movie_details['vote_average'])
        st.write("**Director:**", ", ".join(director) if director else "Not available")

        st.write("**Cast:**", ", ".join(cast) if cast else "Not available")

        st.write("**Genres:**", ", ".join(
            genre['name'] for genre in movie_details['genres']
        ))

        st.write("**Budget:** $", f"{movie_details['budget']:,}")
        st.write("**Revenue:** $", f"{movie_details['revenue']:,}")

    st.subheader("Overview")
    st.write(movie_details['overview'])