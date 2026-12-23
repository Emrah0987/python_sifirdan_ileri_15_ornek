# 8. Seviye - Dosya İşlemleri
# Örnek 4: Satır Satır Oku

with open("isimler.txt","r",encoding="utf-8") as f:
    for satir in f: print(satir.strip())
