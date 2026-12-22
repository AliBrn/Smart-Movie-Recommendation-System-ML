import os
import pickle
from pathlib import Path

import pandas as pd
import requests
import streamlit as st
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# * Dosya yolları: app.py dosyasının konumuna göre bulunur, bu sayede her bilgisayarda çalışır
VERI_KLASORU = Path(__file__).resolve().parent.parent / "Veriler ve Gereksinimler"


# * TMDB API anahtarı koda yazılmaz. Önce secrets.toml dosyasına, sonra ortam değişkenine bakılır
def get_api_key():
    try:
        return st.secrets["TMDB_API_KEY"]
    except (FileNotFoundError, KeyError):
        return os.environ.get("TMDB_API_KEY")


#  ! API ile film afişi çekme fonksiyonu
@st.cache_data(show_spinner=False)
def fetch_poster(movie_id, api_key):
    url = f"https://api.themoviedb.org/3/movie/{movie_id}"
    try:
        response = requests.get(url, params={"api_key": api_key, "language": "en-US"}, timeout=10)
        response.raise_for_status()
        poster_path = response.json().get("poster_path")  # Örnek: "/kqjL17yufvn9OVLyXYpvtyrFfak.jpg"
    except requests.RequestException:
        return None
    if not poster_path:  # Bazı filmlerin afişi yoktur
        return None
    return "https://image.tmdb.org/t/p/w500" + poster_path  # Dosya yolunun başına TMDB görsel adresi eklenir


# * Model ve veri yükleme (cache sayesinde yalnızca bir kez yapılır)
@st.cache_resource(show_spinner="Filmler yükleniyor...")
def load_data():
    with open(VERI_KLASORU / "movie_dict.pkl", "rb") as f:
        movies = pd.DataFrame(pickle.load(f)).reset_index(drop=True)

    # similarity.pkl Git LFS ile saklanır. İnmemişse benzerlikler film etiketlerinden yeniden hesaplanır
    similarity_path = VERI_KLASORU / "similarity.pkl"
    if similarity_path.exists() and similarity_path.stat().st_size > 1_000_000:
        with open(similarity_path, "rb") as f:
            similarity = pickle.load(f)
    else:
        vectors = CountVectorizer(max_features=5000, stop_words="english").fit_transform(movies["tags"])
        similarity = cosine_similarity(vectors)
    return movies, similarity


# ! Film öneri fonksiyonu: en benzer 5 filmi döndürür (filmin kendisi hariç)
def recommend(movie, movies, similarity):
    index = movies[movies["title"] == movie].index[0]
    distances = sorted(enumerate(similarity[index]), reverse=True, key=lambda x: x[1])
    benzer = [i for i, _ in distances if i != index][:5]
    return movies.iloc[benzer][["movie_id", "title"]].to_dict("records")


#  *  Uygulama başlığı
st.header("Movie Recommender System")

movies, similarity = load_data()
api_key = get_api_key()

# ? Film seçimi
selected_movie = st.selectbox("Type or select a movie from the dropdown", movies["title"].values)

# ! Öneri butonu ve sonuçların gösterimi
if st.button("Show Recommendation", icon="😃"):
    if not api_key:
        st.info("TMDB API anahtarı bulunamadı, filmler afişsiz gösteriliyor. Kurulum için README dosyasına bakın.")
    for column, film in zip(st.columns(5), recommend(selected_movie, movies, similarity)):
        with column:
            poster = fetch_poster(film["movie_id"], api_key) if api_key else None
            if poster:
                st.image(poster, width=150)
            st.write(film["title"])  # Ad posterin altında: uzun adlar posterlerin hizasını bozmaz

# * Buton tasarımı (CSS)
st.markdown(
    """
    <style>
    .stButton>button {
        background-color: #F5DEB3;
        color: #3b2f1a;
        font-size: 16px;
        padding: 10px 24px;
        border-radius: 8px;
        border: none;
    }
    .stButton>button:hover, .stButton>button:active, .stButton>button:focus {
        background-color: #E0C085;
        color: #3b2f1a !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)