# 16. Seviye - SQLite Veritabanı
# Örnek 5: WHERE

import sqlite3
con=sqlite3.connect("okul.db")
for row in con.execute("SELECT * FROM ogrenci WHERE notu>=?",(50,)): print(row)
con.close()
