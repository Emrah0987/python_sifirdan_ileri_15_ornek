# 18. Seviye - Gerçek Proje Uygulamaları
# Örnek 14: Dosyalı Not Sistemi

ad=input("Ad: "); notu=input("Not: ")
with open("notlar.txt","a",encoding="utf-8") as f: f.write(f"{ad},{notu}\n")
