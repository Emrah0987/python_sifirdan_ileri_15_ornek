# 16. Seviye - SQLite Veritabanı
# Örnek 12: LIKE

import sqlite3
con=sqlite3.connect("okul.db"); print(con.execute("SELECT * FROM ogrenci WHERE ad LIKE ?",("A%",)).fetchall()); con.close()
