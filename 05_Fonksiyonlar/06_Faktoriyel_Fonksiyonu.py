# 5. Seviye - Fonksiyonlar
# Örnek 6: Faktöriyel Fonksiyonu

def faktoriyel(n):
    s=1
    for i in range(1,n+1): s*=i
    return s
print(faktoriyel(5))
