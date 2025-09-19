# streamlit_app.py

import streamlit as st
from movie_data_processor import load_and_prepare_data, filter_movies

# Load data
st.title("🎬 Movie Recommender App")
st.markdown("A hybrid recommendation system using genres, ratings, and tags.")

@st.cache_data
def get_data():
    return load_and_prepare_data()

data = get_data()

# Get all unique genres
all_genres = set()
for genres in data['genres']:
    all_genres.update(genres.split('|'))
all_genres = sorted(list(all_genres))

# Sidebar filters
st.sidebar.header("📌 Filter Options")
genre = st.sidebar.selectbox("Select Genre", all_genres)
min_rating = st.sidebar.slider("Minimum Rating", 0.0, 5.0, 3.5, 0.5)
tag = st.sidebar.text_input("Optional Tag (e.g., dystopia, romance)")

# Filter movies
results = filter_movies(data, genre=genre, min_rating=min_rating, tag_filter=tag)

# Display
st.subheader(f"🎯 Top {len(results)} movies for genre: {genre}")
st.dataframe(results[['title', 'genres', 'avg_rating', 'tag']].reset_index(drop=True))
