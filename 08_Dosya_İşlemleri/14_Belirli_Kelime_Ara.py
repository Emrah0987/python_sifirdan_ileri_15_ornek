# 8. Seviye - Dosya İşlemleri
# Örnek 14: Belirli Kelime Ara

kelime=input("Kelime: ")
with open("ornek.txt","r",encoding="utf-8") as f: print(kelime in f.read())
