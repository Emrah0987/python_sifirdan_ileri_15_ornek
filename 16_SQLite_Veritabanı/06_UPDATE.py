# 16. Seviye - SQLite Veritabanı
# Örnek 6: UPDATE

import sqlite3
con=sqlite3.connect("okul.db"); con.execute("UPDATE ogrenci SET notu=? WHERE ad=?",(90,"Ali")); con.commit(); con.close()
