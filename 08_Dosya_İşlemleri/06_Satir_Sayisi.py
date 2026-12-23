# 8. Seviye - Dosya İşlemleri
# Örnek 6: Satır Sayısı

with open("ornek.txt","r",encoding="utf-8") as f:
    print(len(f.readlines()))
