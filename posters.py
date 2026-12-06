"""Optional TMDb poster lookup with safe fallbacks when credentials are absent."""
from pathlib import Path

import pandas as pd
import requests
import streamlit as st

CATALOG_PATH = Path("data/deploy/movie_catalog.csv")
TMDB_API_URL = "https://api.themoviedb.org/3/movie/"
TMDB_IMAGE_URL = "https://image.tmdb.org/t/p/w342"


@st.cache_data(show_spinner=False)
def load_links() -> dict[int, int | None]:
    catalog = pd.read_csv(CATALOG_PATH, usecols=["movieId", "tmdbId"])
    links: dict[int, int | None] = {}
    for row in catalog.itertuples(index=False):
        try:
            if pd.isna(row.tmdbId):
                links[int(row.movieId)] = None
            else:
                links[int(row.movieId)] = int(float(row.tmdbId))
        except (TypeError, ValueError):
            links[int(row.movieId)] = None
    return links


def _get_api_key() -> str | None:
    try:
        value = st.secrets.get("TMDB_API_KEY")
        return str(value).strip() if value else None
    except Exception:
        # Streamlit raises when secrets.toml is absent or not configured.
        return None


@st.cache_data(ttl=86400, show_spinner=False)
def get_poster_url(movie_id: int) -> str | None:
    """Return a TMDb poster URL, or None if unavailable."""
    tmdb_id = load_links().get(int(movie_id))
    api_key = _get_api_key()
    if not tmdb_id or not api_key:
        return None

    try:
        response = requests.get(
            f"{TMDB_API_URL}{tmdb_id}",
            params={"api_key": api_key, "language": "en-US"},
            timeout=6,
        )
        response.raise_for_status()
        poster_path = response.json().get("poster_path")
        return f"{TMDB_IMAGE_URL}{poster_path}" if poster_path else None
    except (requests.RequestException, ValueError, TypeError):
        return None
