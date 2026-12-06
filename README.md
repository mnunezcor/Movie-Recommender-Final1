# 🎬 Cinematch — Personalized Movie Recommendation System

Cinematch is a movie discovery prototype that helps users find movies aligned with their interests through a hybrid recommendation approach combining **content-based filtering** and **item-based collaborative filtering**.

The application provides an interactive, three-step experience:

1. **Select Genres:** Choose preferred movie genres to personalize the discovery experience.
2. **Choose Favorite Movies:** Search or browse movies you have enjoyed to establish your preferences.
3. **Discover Recommendations:** Explore personalized hybrid recommendations and refine results using feedback.

## ✨ Key Features

- **Genre-Based Discovery:** Start with your preferred movie genres.
- **Movie Search:** Search the catalog by title or browse available movies.
- **Hybrid Recommendations:** Combine content-based similarity and collaborative filtering.
- **Interactive Feedback:** Like, Dislike, mark movies as Not Seen, or add them to your Watchlist.
- **Recommendation Refinement:** Update recommendations based on positive and negative feedback.
- **Watchlist Management:** Save movies for later, remove titles, and download your watchlist as a CSV file.
- **Movie Posters:** Display movie artwork through the TMDb API, with placeholder images available when posters cannot be retrieved.

## 🧠 Recommendation Approach

Cinematch uses a hybrid recommendation approach that combines two methods:

| Method | Description |
|---|---|
| Content-Based Filtering | Identifies movies with similar characteristics using genre information and movie tag relevance features. |
| Item-Based Collaborative Filtering | Uses patterns in historical user ratings to identify movies that tend to receive similar ratings. |
| Hybrid Model | Combines the two similarity approaches using a 50/50 weighting. |

The current baseline also applies a 0.5 penalty to negative feedback when refining recommendations. These weights are initial model settings, not experimentally optimized parameters.

### User Feedback Behavior

- **Like:** Adds a positive preference signal.
- **Dislike:** Adds a negative preference signal.
- **Not Seen:** Remains neutral and is not treated as positive or negative feedback.
- **Watchlist:** Saves the movie and excludes it from subsequent recommendations during the current session.

Movies already displayed in the current recommendation session are temporarily excluded from later batches to reduce repeated recommendations. This is a session-level display rule, not a negative preference.

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone <https://github.com/mnunezcor/Movie-Recommender-Final1>
cd <Movie-Recommender-Final1>
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```bash
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Start the application

```bash
streamlit run app.py
```

The application will open locally in your browser.

### Required Project Assets

The application expects the following files to be available in the repository:

```text
data/
└── deploy/
    └── movie_catalog.csv

models/
├── knn_similarity.csv
└── content_similarity.csv
```

Make sure these files are included and accessible when setting up the application.

## 🖼️ TMDb Poster Integration

Cinematch uses [The Movie Database (TMDb)](https://www.themoviedb.org/) API to retrieve movie poster images.

Poster integration is optional. Without an API key, the application displays placeholder images instead of requiring poster retrieval.

### Local Configuration

Create a `.streamlit/secrets.toml` file:

```toml
TMDB_API_KEY = "your_tmdb_api_key"
```

### Streamlit Community Cloud Configuration

For the deployed application:

1. Open the app settings in Streamlit Community Cloud.
2. Navigate to **Secrets**.
3. Add your `TMDB_API_KEY`.
4. Save the configuration and reboot the application if needed.

**Important:** Never commit API keys, credentials, or other secrets to GitHub.

This product uses the TMDB API but is not endorsed or certified by TMDB.

## 📊 Data and Project Scope

Cinematch currently runs on a reduced sample catalog and precomputed similarity matrices derived from the team's movie recommendation dataset.

The sample-based deployment is intended to demonstrate the application's recommendation workflow and interactive functionality. It is a working prototype rather than a production-scale recommendation service.

Current limitations include:

- Recommendations are restricted to the available sample catalog.
- The hybrid weighting and negative-feedback penalty are baseline settings and have not been established as optimal.
- Model performance should be evaluated by comparing content-based, collaborative filtering, and hybrid approaches.
- The reduced sample may not fully represent the diversity of the original dataset.

## 🛠️ Technology Stack

- **Python** — Application and recommendation logic
- **Streamlit** — Interactive web application
- **Pandas & NumPy** — Data processing
- **SciPy & Scikit-learn** — Similarity calculations and machine learning
- **Requests** — TMDb API integration
- **GitHub** — Source code and project version control
- **Streamlit Community Cloud** — Application deployment

## 👥 Project Team

Developed as part of a graduate business analytics project, applying machine learning concepts to personalized movie discovery.

---

**Cinematch — Discover your next favorite movie.**
