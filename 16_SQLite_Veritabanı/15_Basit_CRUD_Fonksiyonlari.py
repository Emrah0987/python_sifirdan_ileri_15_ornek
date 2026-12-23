# 16. Seviye - SQLite Veritabanı
# Örnek 15: Basit CRUD Fonksiyonları

import sqlite3
def ekle(ad,notu):
    with sqlite3.connect("okul.db") as c:
        c.execute("CREATE TABLE IF NOT EXISTS ogrenci(id INTEGER PRIMARY KEY, ad TEXT, notu INTEGER)")
        c.execute("INSERT INTO ogrenci(ad,notu) VALUES(?,?)",(ad,notu))
ekle("Mehmet",75)
