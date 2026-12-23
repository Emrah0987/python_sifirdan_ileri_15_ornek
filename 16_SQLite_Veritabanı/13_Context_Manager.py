# 16. Seviye - SQLite Veritabanı
# Örnek 13: Context Manager

import sqlite3
with sqlite3.connect("okul.db") as con:
    print(con.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall())
