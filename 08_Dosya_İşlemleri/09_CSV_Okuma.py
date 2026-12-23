# 8. Seviye - Dosya İşlemleri
# Örnek 9: CSV Okuma

import csv
with open("veri.csv","r",encoding="utf-8") as f:
    for satir in csv.reader(f): print(satir)
