# 16. Seviye - SQLite Veritabanı
# Örnek 4: Kayıt Listele

import sqlite3
con=sqlite3.connect("okul.db")
for row in con.execute("SELECT * FROM ogrenci"): print(row)
con.close()
