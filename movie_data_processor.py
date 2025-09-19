# movie_data_processor.py

import pandas as pd

def load_and_prepare_data():
    # Load datasets
    movies = pd.read_csv(r"datasets/movies.csv")
    ratings = pd.read_csv(r"datasets/ratings.csv")
    tags = pd.read_csv(r"datasets/tags.csv")

    # Average rating per movie
    avg_ratings = ratings.groupby('movieId')['rating'].mean().reset_index()
    avg_ratings.columns = ['movieId', 'avg_rating']

    # Merge movies with average ratings
    movie_data = pd.merge(movies, avg_ratings, on='movieId')

    # Add first tag per movie (optional)
    top_tags = tags.groupby('movieId')['tag'].first().reset_index()
    movie_data = pd.merge(movie_data, top_tags, on='movieId', how='left')

    return movie_data


def filter_movies(movie_data, genre='Comedy', min_rating=4.0, tag_filter=None, top_n=10):
    filtered = movie_data[
        (movie_data['genres'].str.contains(genre)) &
        (movie_data['avg_rating'] >= min_rating)
    ]

    if tag_filter:
        filtered = filtered[filtered['tag'].str.contains(tag_filter, na=False)]

    return filtered.sort_values(by='avg_rating', ascending=False).head(top_n)
