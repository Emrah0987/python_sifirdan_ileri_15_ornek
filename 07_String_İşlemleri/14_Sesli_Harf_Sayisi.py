# 7. Seviye - String İşlemleri
# Örnek 14: Sesli Harf Sayısı

m=input("Metin: ").lower()
print(sum(1 for c in m if c in "aeıioöuü"))
