import streamlit as st
import pickle
import pandas as pd
import requests

st.set_page_config(page_title="Movie Recommender", layout="wide")

# helper to get poster from TMDB poster_path
def get_poster(poster_path):
    if not poster_path or poster_path == 'nan':
        return "https://via.placeholder.com/342x513?text=No+Poster"
    base_url = "https://image.tmdb.org/t/p/w500"
    return base_url + poster_path

@st.cache_data
def load_models():
    movies = pickle.load(open("models/movies_df.pkl", "rb"))
    similarity = pickle.load(open("models/similarity.pkl", "rb"))
    return movies, similarity

movies, similarity = load_models()
titles = movies['title'].values

st.title("🎬 Movie Recommender (Demo)")
st.markdown("Type or select a movie and click **Recommend**. Posters are fetched live from TMDB.")

selected_movie = st.selectbox("Choose a movie", titles)

def recommend(title, n=5):
    if title not in movies['title'].values:
        return [], []
    idx = int(movies[movies['title'] == title].index[0])
    distances = list(enumerate(similarity[idx]))
    distances = sorted(distances, key=lambda x: x[1], reverse=True)[1:n+1]
    rec_titles = [movies.iloc[i[0]]['title'] for i in distances]
    rec_posters = [get_poster(movies.iloc[i[0]]['poster_path']) for i in distances]
    return rec_titles, rec_posters

if st.button("Recommend"):
    rec_titles, rec_posters = recommend(selected_movie, n=5)
    if not rec_titles:
        st.warning("Movie not found in demo dataset.")
    else:
        cols = st.columns(5)
        for col, t, p in zip(cols, rec_titles, rec_posters):
            try:
                col.image(p, use_column_width=True)
            except:
                col.write("Poster not available")
            col.caption(t)

st.markdown("---")
st.markdown("This is a small demo. To run the full project, add the TMDB CSV files into `dataset/` and preprocess to build `models/movies_df.pkl` and `models/similarity.pkl`.")
