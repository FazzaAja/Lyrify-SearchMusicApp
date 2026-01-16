from flask import Flask
from sklearn.feature_extraction.text import TfidfVectorizer
import pandas as pd
import os
import re

app = Flask(__name__)

# --- CONFIGURATION ---
CSV_FILE = 'songs.csv'

def clean_text(text):
    """
    Fungsi untuk membersihkan teks secara ekstrim:
    - Menghapus semua karakter selain huruf dan angka (termasuk spasi dan simbol)
    - Mengubah ke huruf kecil
    Contoh: "Bad Guy!" -> "badguy"
    """
    if not isinstance(text, str):
        return ""
    # Hanya ambil huruf dan angka (Hapus spasi \s)
    text = re.sub(r'[^a-zA-Z0-9]', '', text)
    return text.lower()

def load_data():
    """
    Fungsi untuk memuat data lagu dari file CSV.
    - Mengisi nilai kosong pada kolom lirik, judul, dan artis
    - Menggabungkan judul, artis, dan lirik menjadi satu string (dengan bobot lebih pada judul dan artis)
    - Membersihkan teks gabungan untuk keperluan pencarian
    Return: DataFrame atau None jika gagal
    """
    if not os.path.exists(CSV_FILE):
        return None
    try:
        df = pd.read_csv(CSV_FILE, encoding='utf-8')
        df['lirik'] = df['lirik'].fillna('')
        df['judul'] = df['judul'].fillna('Unknown')
        df['artis'] = df['artis'].fillna('Unknown')
        # Gabungkan data. Spasi antar kata akan hilang saat masuk clean_text, 
        # tapi itu bagus untuk toleransi typo spasi.
        df['combined_text'] = (df['judul']) * 3 + (df['artis']) * 2 + df['lirik']
        df['clean_text'] = df['combined_text'].apply(clean_text)
        return df
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return None

# --- INIT MODEL ---
df = load_data()
tfidf_vectorizer = None
tfidf_matrix = None

if df is not None and not df.empty:
    tfidf_vectorizer = TfidfVectorizer(
        # Ganti ke 'char' murni karena kita sudah menghapus batas kata (spasi)
        analyzer='char',
        ngram_range=(3, 5), # Tetap cek per 3-5 huruf
        min_df=1,
        sublinear_tf=True
    )
    tfidf_matrix = tfidf_vectorizer.fit_transform(df['clean_text'])