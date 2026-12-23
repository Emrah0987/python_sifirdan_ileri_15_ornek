# 16. Seviye - SQLite Veritabanı
# Örnek 2: Tablo Oluştur

import sqlite3
con=sqlite3.connect("okul.db"); cur=con.cursor(); cur.execute("CREATE TABLE IF NOT EXISTS ogrenci(id INTEGER PRIMARY KEY, ad TEXT, notu INTEGER)"); con.commit(); con.close()
