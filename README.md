# 🎬 Akıllı Film Öneri Sistemi

![Uygulama ekran görüntüsü](Resim.png)

Bu proje, Streamlit arayüzüne sahip bir film öneri sistemidir. Bir film seçtiğinizde, kosinüs benzerliği kullanarak en benzer 5 filmi bulur ve TMDB API aracılığıyla afişlerini gösterir.

## 📌 Proje Özeti

- Proje Google Colab üzerinde geliştirildi.
- Her filmin özeti, türü, anahtar kelimeleri, ilk 3 oyuncusu ve yönetmeni tek bir metinde birleştirildi.
- Metinler **CountVectorizer** ile sayısal vektörlere dönüştürüldü (5000 kelime).
- Filmler arası benzerlikler **Cosine Similarity** ile hesaplandı.
- Seçilen filme en çok benzeyen 5 film öneriliyor. Örneğin *Avatar* için *Aliens* ve *Moonraker* gibi filmler çıkıyor.
- Arayüz **Streamlit** ile oluşturuldu.

## 📁 Klasör Yapısı

```
Smart Movie Recommendation Model/
├── System/
│   ├── app.py                    # Streamlit arayüzü
│   └── Smart_Movie_Recom.ipynb   # Google Colab geliştirme dosyası
└── Veriler ve Gereksinimler/
    ├── movies.csv                # Film bilgileri
    ├── credits.csv               # Oyuncu ve ekip bilgileri
    ├── movie_dict.pkl            # İşlenmiş film verisi
    ├── similarity.pkl            # Benzerlik matrisi (Git LFS)
    └── requirements.txt          # Gerekli kütüphaneler
```

## 🚀 Nasıl Çalıştırılır?

```bash
# 1. Projeyi klonla
git clone https://github.com/AliBrn/Smart-Movie-Recommendation-System-ML.git
cd "Smart-Movie-Recommendation-System-ML/Smart Movie Recommendation Model"

# 2. Gerekli kütüphaneleri yükle
pip install -r "Veriler ve Gereksinimler/requirements.txt"

# 3. Uygulamayı başlat
streamlit run System/app.py
```

`similarity.pkl` Git LFS ile saklanır. Dosya inmemişse uygulama benzerlikleri kendisi hesaplar, bu durumda öneriler biraz farklı olabilir.

## 🔑 Film Afişleri (isteğe bağlı)

Afişler için ücretsiz bir [TMDB API anahtarı](https://www.themoviedb.org/settings/api) gerekir. Anahtar olmadan da öneriler çalışır, yalnızca afişler görünmez.

`Smart Movie Recommendation Model` klasöründe `.streamlit/secrets.toml` adlı bir dosya oluşturup içine şunu yazın:

```toml
TMDB_API_KEY = "kendi_anahtariniz"
```

Bu dosyayı GitHub'a yüklemeyin.

## 📊 Veri Seti

**TMDB 5000 Movie Dataset** — [Kaggle](https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata)

Bu ürün TMDB API'sini kullanır, ancak TMDB tarafından onaylanmamış veya sertifikalandırılmamıştır.
