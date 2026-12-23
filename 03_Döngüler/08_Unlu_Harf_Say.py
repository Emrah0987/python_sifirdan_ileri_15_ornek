# 3. Seviye - Döngüler
# Örnek 8: Ünlü Harf Say

metin=input("Metin: ").lower()
say=0
for ch in metin:
    if ch in "aeıioöuü": say+=1
print(say)
