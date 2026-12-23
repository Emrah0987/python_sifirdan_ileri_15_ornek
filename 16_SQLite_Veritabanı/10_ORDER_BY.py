# 16. Seviye - SQLite Veritabanı
# Örnek 10: ORDER BY

import sqlite3
con=sqlite3.connect("okul.db")
print(con.execute("SELECT * FROM ogrenci ORDER BY notu DESC").fetchall()); con.close()
