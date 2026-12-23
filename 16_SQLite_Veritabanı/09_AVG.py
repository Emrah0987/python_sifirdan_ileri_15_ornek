# 16. Seviye - SQLite Veritabanı
# Örnek 9: AVG

import sqlite3
con=sqlite3.connect("okul.db"); print(con.execute("SELECT AVG(notu) FROM ogrenci").fetchone()[0]); con.close()
