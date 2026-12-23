# 16. Seviye - SQLite Veritabanı
# Örnek 11: LIMIT

import sqlite3
con=sqlite3.connect("okul.db"); print(con.execute("SELECT * FROM ogrenci LIMIT 3").fetchall()); con.close()
