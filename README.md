<<<<<<< HEAD
# Movie Recommender (Demo)

This is a **GitHub-ready** Movie Recommendation System project (demo).  
It includes a small demo dataset and a Streamlit app that fetches movie posters live from TMDB.

## What is included
- `app.py` — Streamlit app (shows top-5 recommendations with posters)
- `models/movies_df.pkl` — small demo Pandas DataFrame with `title`, `movie_id`, `poster_path`
- `models/similarity.pkl` — similarity matrix used by the app
- `requirements.txt` — Python packages needed
- `dataset/` — (empty) place to add full TMDB CSVs if you have them

## How to run (recommended)
1. Create a virtual environment (optional but recommended):
   ```
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```
2. Run the Streamlit app:
   ```
   streamlit run app.py
   ```
3. The app will open in your browser. It fetches posters from TMDB live, so make sure your computer is online.

## If you want the full TMDB dataset
- Download `tmdb_5000_movies.csv` and `tmdb_5000_credits.csv` from Kaggle (TMDB 5000 dataset).
- Put them into the `dataset/` folder and run the preprocessing notebook (not included in this demo) to build full `models/movies_df.pkl` and `models/similarity.pkl`.

## Notes about GitHub
To upload to GitHub:
```
git init
git branch -M main
git remote add origin https://github.com/<your-username>/<repo-name>.git
git add .
git commit -m "Initial commit"
git push -u origin main
```
Use your GitHub username and a Personal Access Token (PAT) when prompted for password.

Enjoy the demo! 🎬

