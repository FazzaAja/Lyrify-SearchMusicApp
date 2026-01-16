# Lyrify: AI-Powered Lyrics Search

Lyrify adalah aplikasi pencarian lirik lagu berbasis AI yang memungkinkan pengguna mencari lagu hanya dengan mengetikkan potongan lirik yang diingat, tanpa harus tahu judul atau artisnya.

## Fitur Utama

- Pencarian lirik lagu dengan toleransi typo dan spasi
- Hasil pencarian menampilkan judul, artis, dan cuplikan lirik yang relevan
- Tampilan modern dan responsif

## Struktur Proyek

```
app.py                # Inisialisasi Flask, pemrosesan data, dan model
views.py              # Routing utama dan logika pencarian
songs.csv             # Dataset lagu (judul, artis, lirik)
static/
  css/style.css       # Style utama
  js/script.js        # Script interaktif
templates/
  index.html          # Layout halaman utama
run.py                # Entry point untuk menjalankan aplikasi
```

## Cara Menjalankan

1. Pastikan Python 3.x sudah terinstal.
2. Install dependensi:
   ```bash
   pip install flask scikit-learn pandas
   ```
3. Jalankan aplikasi:
   ```bash
   python run.py
   ```
4. Buka browser ke `http://localhost:5000`

## Penjelasan Singkat Kode

- **app.py**:
  - Membersihkan dan memuat data lagu dari CSV
  - Menyiapkan model TF-IDF berbasis karakter untuk pencarian fuzzy
- **views.py**:
  - Routing utama ('/') untuk pencarian
  - Fungsi highlight hasil pencarian pada lirik
- **index.html**:
  - Form input query, hasil pencarian, dan tampilan responsif

## Kontribusi

Pull request dan issue sangat terbuka untuk pengembangan lebih lanjut!

## Lisensi

MIT License
