from flask import render_template, request
from sklearn.metrics.pairwise import cosine_similarity
import re
# Import dari app.py
from app import app, df, tfidf_matrix, tfidf_vectorizer, clean_text, load_data

# --- HELPER: FUZZY HIGHLIGHTER ---
def get_highlighted_snippet(full_text, query):
    """
    Fungsi untuk menyorot (highlight) bagian lirik yang cocok dengan query pencarian,
    meskipun user lupa spasi atau ada typo spasi.
    Contoh: Query "badguy" akan menemukan "bad guy" di lirik.
    Mengembalikan potongan lirik dengan highlight pada bagian yang cocok.
    """
    # 1. Ambil karakter intinya saja (misal: "badguy")
    raw_query = re.sub(r'[^a-zA-Z0-9]', '', query).lower()
    
    if not raw_query:
        return full_text[:200] + "..."

    # 2. Buat Pola Regex 'Fuzzy Space'
    # Kita sisipkan \s* (spasi opsional) di antara setiap huruf query
    # "badguy" menjadi regex "b\s*a\s*d\s*g\s*u\s*y"
    # Ini akan cocok dengan "badguy", "bad guy", atau "b a d g u y"
    fuzzy_pattern = r"\s*".join(list(re.escape(raw_query)))
    
    match_index = -1
    match_object = None

    # 3. Cari di teks asli menggunakan Regex tersebut
    match_object = re.search(fuzzy_pattern, full_text, re.IGNORECASE)
    
    if match_object:
        match_index = match_object.start()
        end_index = match_object.end()
        
        # Ambil teks asli yang ditemukan (misal user ketik 'badguy', ketemu 'Bad Guy')
        found_text = full_text[match_index:end_index]
        
        # Tentukan area potong (Snippet Window)
        start_pos = max(0, match_index - 50)
        end_pos = min(len(full_text), end_index + 100)
        
        # Potong bagian-bagiannya
        prefix_text = full_text[start_pos:match_index]
        suffix_text = full_text[end_index:end_pos]
        
        # Tambahkan elipsis (...)
        prefix_dots = "..." if start_pos > 0 else ""
        suffix_dots = "..." if end_pos < len(full_text) else ""
        
        # RAKIT KEMBALI DENGAN HIGHLIGHT
        final_snippet = f"{prefix_dots}{prefix_text}<mark>{found_text}</mark>{suffix_text}{suffix_dots}"
        
        return final_snippet
    else:
        # Fallback jika regex gagal (jarang terjadi jika search AI berhasil)
        return full_text[:200] + "..."

# --- ROUTE UTAMA ---
@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Route utama aplikasi:
    - Menangani GET dan POST pada halaman utama ('/')
    - Jika POST, lakukan pencarian lirik berdasarkan query user
    - Hasil pencarian dan error akan dikirim ke template index.html
    """
    global df, tfidf_matrix, tfidf_vectorizer
    
    # Reload data check
    if df is None or df.empty:
        df = load_data()
        if df is not None:
             tfidf_vectorizer.fit(df['clean_text'])
             tfidf_matrix = tfidf_vectorizer.transform(df['clean_text'])

    hasil_pencarian = []
    query = ""
    error_msg = ""
    
    if request.method == 'POST':
        query = request.form.get('query', '')
        
        if query and df is not None and not df.empty:
            try:
                # Bersihkan query dengan metode ekstrim (tanpa spasi)
                clean_q = clean_text(query)
                
                query_vec = tfidf_vectorizer.transform([clean_q])
                cosine_scores = cosine_similarity(query_vec, tfidf_matrix).flatten()
                related_docs_indices = cosine_scores.argsort()[::-1]
                
                found = False
                for i in related_docs_indices[:10]:
                    score = cosine_scores[i]
                    
                    # Threshold bisa sangat rendah karena pencocokan karakter sangat spesifik
                    if score > 0.05: 
                        found = True
                        row = df.iloc[i]
                        
                        # Snippet logic baru
                        lirik_satu_baris = row['lirik'].replace('\n', ' ').replace('\r', '')
                        snippet_highlight = get_highlighted_snippet(lirik_satu_baris, query)

                        full_lirik_html = row['lirik'].replace('\n', '<br>')

                        hasil_pencarian.append({
                            'judul': row['judul'],
                            'artis': row['artis'],
                            'lirik_preview': snippet_highlight,
                            'lirik_full': full_lirik_html,
                            'score': round(score * 100, 1)
                        })
                
                if not found: pass 
                    
            except Exception as e:
                error_msg = f"Error processing: {e}"
        
        elif df is None or df.empty:
            error_msg = "Database error."

    return render_template('index.html', results=hasil_pencarian, query=query, error=error_msg)