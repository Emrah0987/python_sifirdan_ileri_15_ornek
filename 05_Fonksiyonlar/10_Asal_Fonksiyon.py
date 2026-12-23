# 5. Seviye - Fonksiyonlar
# Örnek 10: Asal Fonksiyon

def asal_mi(n):
    if n<2: return False
    for i in range(2,int(n**0.5)+1):
        if n%i==0: return False
    return True
print(asal_mi(17))
