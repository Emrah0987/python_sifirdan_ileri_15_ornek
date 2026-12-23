# 2. Seviye - Karar Yapıları
# Örnek 11: Artık Yıl

y=int(input("Yıl: "))
if (y%400==0) or (y%4==0 and y%100!=0): print("Artık yıl")
else: print("Değil")
