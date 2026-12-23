# 16. Seviye - SQLite Veritabanı
# Örnek 8: COUNT

import sqlite3
con=sqlite3.connect("okul.db"); print(con.execute("SELECT COUNT(*) FROM ogrenci").fetchone()[0]); con.close()
