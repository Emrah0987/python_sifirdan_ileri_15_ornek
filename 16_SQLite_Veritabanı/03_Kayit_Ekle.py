# 16. Seviye - SQLite Veritabanı
# Örnek 3: Kayıt Ekle

import sqlite3
con=sqlite3.connect("okul.db"); con.execute("CREATE TABLE IF NOT EXISTS ogrenci(id INTEGER PRIMARY KEY, ad TEXT, notu INTEGER)"); con.execute("INSERT INTO ogrenci(ad,notu) VALUES(?,?)",("Ali",85)); con.commit(); con.close()
