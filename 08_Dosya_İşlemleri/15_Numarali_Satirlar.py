# 8. Seviye - Dosya İşlemleri
# Örnek 15: Numaralı Satırlar

with open("ornek.txt","r",encoding="utf-8") as f:
    for i,s in enumerate(f,1): print(i,s.strip())
