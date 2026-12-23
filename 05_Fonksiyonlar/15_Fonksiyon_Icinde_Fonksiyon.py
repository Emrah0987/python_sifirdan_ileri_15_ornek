# 5. Seviye - Fonksiyonlar
# Örnek 15: Fonksiyon İçinde Fonksiyon

def dis(x):
    def ic(y): return y*2
    return ic(x)+1
print(dis(5))
