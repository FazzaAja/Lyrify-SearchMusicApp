# Import app dari app.py
from app import app
# Import views agar route '/' terdaftar ke dalam app
import views

if __name__ == '__main__':
    print("Menenjalankan Lyrify Server...")
    app.run(debug=True)