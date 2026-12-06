# Cinematch — Final Development Version

Cinematch is a three-step movie discovery prototype:

1. Select preferred genres.
2. Search or browse movies you have enjoyed.
3. Explore hybrid recommendations and refine them with Like, Dislike, Not Seen, or Watchlist feedback.

## Run locally

```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

The application expects these project assets:

- `data/deploy/movie_catalog.csv`
- `models/knn_similarity.csv`
- `models/content_similarity.csv`

## Optional TMDb posters

Posters are optional. Without a TMDb key, Cinematch displays a placeholder instead of failing.

For local development, create `.streamlit/secrets.toml`:

```toml
TMDB_API_KEY = "your_tmdb_api_key"
```

For Streamlit Community Cloud, add `TMDB_API_KEY` under the app's Secrets settings. Never commit secrets to GitHub.

## Recommendation behavior

The current baseline retains the team's 50/50 blend of item-based collaborative filtering and content-based similarity, with a 0.5 negative-feedback penalty. These weights are not presented as optimized; compare KNN, content-based, and hybrid performance before changing them.

- Like: adds a positive preference signal.
- Dislike: adds a negative preference signal.
- Not Seen: neutral; it is not used as a positive or negative signal.
- Watchlist: saves the movie and excludes it from subsequent recommendations in the current session.

Movies already shown in the current recommendation session are temporarily excluded from later batches to avoid immediately repeating the same titles. This is a display/session rule, not a negative preference.

## Data note

This deployment uses a reduced sample catalog and precomputed similarity matrices. It is a prototype, not a production-scale recommendation service.
