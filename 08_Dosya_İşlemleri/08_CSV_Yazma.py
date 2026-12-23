# 8. Seviye - Dosya İşlemleri
# Örnek 8: CSV Yazma

import csv
with open("veri.csv","w",newline="",encoding="utf-8") as f:
    y=csv.writer(f); y.writerow(["Ad","Not"]); y.writerow(["Ali",85])
