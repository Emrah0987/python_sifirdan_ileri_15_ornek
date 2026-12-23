# 18. Seviye - Gerçek Proje Uygulamaları
# Örnek 8: Basit POS

urunler={"kalem":10,"defter":25}
toplam=0
for _ in range(2):
    u=input("Ürün: "); toplam+=urunler.get(u,0)
print("Toplam:",toplam)
