# Movie Recommender - Demo Notebook

This markdown file describes the preprocessing steps you'd normally run on the full TMDB dataset.

1. Load `tmdb_5000_movies.csv` and `tmdb_5000_credits.csv`.
2. Merge on `title`.
3. Extract `genres`, `keywords`, `cast` (top 3), `crew` (director).
4. Create `tags` column and vectorize using CountVectorizer or TfidfVectorizer.
5. Compute cosine similarity and save `models/similarity.pkl` and `models/movies_df.pkl`.
