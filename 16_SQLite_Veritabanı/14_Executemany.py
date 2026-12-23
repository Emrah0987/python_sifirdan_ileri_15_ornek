# 16. Seviye - SQLite Veritabanı
# Örnek 14: Executemany

import sqlite3
veri=[("Ali",70),("Ayşe",90)]
with sqlite3.connect("okul.db") as con:
    con.execute("CREATE TABLE IF NOT EXISTS ogrenci(id INTEGER PRIMARY KEY, ad TEXT, notu INTEGER)")
    con.executemany("INSERT INTO ogrenci(ad,notu) VALUES(?,?)",veri)
