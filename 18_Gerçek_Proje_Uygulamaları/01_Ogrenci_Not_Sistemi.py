# 18. Seviye - Gerçek Proje Uygulamaları
# Örnek 1: Öğrenci Not Sistemi

ogr=[]
for _ in range(3):
    ad=input("Ad: "); notu=float(input("Not: ")); ogr.append({"ad":ad,"not":notu})
for o in ogr: print(o["ad"],o["not"],"Geçti" if o["not"]>=50 else "Kaldı")
