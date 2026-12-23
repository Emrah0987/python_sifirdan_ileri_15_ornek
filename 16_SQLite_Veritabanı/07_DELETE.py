# 16. Seviye - SQLite Veritabanı
# Örnek 7: DELETE

import sqlite3
con=sqlite3.connect("okul.db"); con.execute("DELETE FROM ogrenci WHERE ad=?",("Ali",)); con.commit(); con.close()
