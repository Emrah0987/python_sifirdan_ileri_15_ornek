# 8. Seviye - Dosya İşlemleri
# Örnek 7: Kelime Sayısı

with open("ornek.txt","r",encoding="utf-8") as f:
    print(len(f.read().split()))
