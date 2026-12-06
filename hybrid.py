"""Hybrid movie recommender combining item-based CF and content similarity."""
from pathlib import Path

import pandas as pd
import streamlit as st

MODEL_DIR = Path("models")
CATALOG_PATH = Path("data/deploy/movie_catalog.csv")

# Baseline weights retained from the team's existing model.
KNN_WEIGHT = 0.50
CONTENT_WEIGHT = 0.50
NEGATIVE_WEIGHT = 0.50


@st.cache_data(show_spinner=False)
def _load_model_assets() -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Load and align the catalog and precomputed similarity matrices once."""
    catalog = pd.read_csv(CATALOG_PATH)
    knn = pd.read_csv(MODEL_DIR / "knn_similarity.csv", index_col=0)
    content = pd.read_csv(MODEL_DIR / "content_similarity.csv", index_col=0)

    knn.index = knn.index.astype(int)
    knn.columns = knn.columns.astype(int)
    content.index = content.index.astype(int)
    content.columns = content.columns.astype(int)

    common_ids = sorted(
        set(knn.index)
        & set(knn.columns)
        & set(content.index)
        & set(content.columns)
    )
    if not common_ids:
        raise ValueError("The collaborative and content similarity matrices have no movie IDs in common.")

    knn = knn.loc[common_ids, common_ids].astype(float)
    content = content.loc[common_ids, common_ids].astype(float)
    hybrid = (KNN_WEIGHT * knn) + (CONTENT_WEIGHT * content)
    catalog["movieId"] = catalog["movieId"].astype(int)
    return catalog, hybrid, knn


def recommend_hybrid(
    liked_movies,
    disliked_movies=None,
    exclude_movies=None,
    top_n: int = 10,
) -> pd.DataFrame:
    """Return top hybrid recommendations for the supplied movie preferences.

    `liked_movies` are positive preference seeds. `disliked_movies` reduce
    similarity scores. `exclude_movies` are omitted from the returned list;
    exclusion does not change their positive/negative model contribution.
    """
    catalog, hybrid_similarity, _ = _load_model_assets()
    model_ids = set(hybrid_similarity.index)

    def normalize_ids(values) -> list[int]:
        normalized = []
        for value in values or []:
            try:
                movie_id = int(value)
            except (TypeError, ValueError):
                continue
            if movie_id in model_ids and movie_id not in normalized:
                normalized.append(movie_id)
        return normalized

    liked = normalize_ids(liked_movies)
    disliked = normalize_ids(disliked_movies)
    excluded = set(normalize_ids(exclude_movies))

    # A movie cannot simultaneously be a positive and negative seed.
    liked = [movie_id for movie_id in liked if movie_id not in set(disliked)]
    if not liked or top_n <= 0:
        return pd.DataFrame(columns=["movieId", "hybrid_score", "title", "genres"])

    positive_scores = hybrid_similarity.loc[liked].mean(axis=0)
    if disliked:
        negative_scores = hybrid_similarity.loc[disliked].mean(axis=0)
    else:
        negative_scores = pd.Series(0.0, index=hybrid_similarity.columns)

    final_scores = positive_scores - (NEGATIVE_WEIGHT * negative_scores)
    excluded.update(liked)
    excluded.update(disliked)
    final_scores = final_scores.drop(labels=list(excluded), errors="ignore")

    top_scores = final_scores.nlargest(int(top_n))
    results = pd.DataFrame({
        "movieId": top_scores.index.astype(int),
        "hybrid_score": top_scores.values.astype(float),
    })
    results = results.merge(
        catalog[["movieId", "title", "genres"]],
        on="movieId",
        how="left",
    )
    return results


if __name__ == "__main__":
    sample = recommend_hybrid(liked_movies=[2571, 260], disliked_movies=[480], top_n=10)
    print(sample.to_string(index=False))
