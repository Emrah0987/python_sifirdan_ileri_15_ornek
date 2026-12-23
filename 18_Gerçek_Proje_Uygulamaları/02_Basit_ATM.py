# 18. Seviye - Gerçek Proje Uygulamaları
# Örnek 2: Basit ATM

bakiye=1000
while True:
    sec=input("1-Bakiye 2-Çek 3-Çıkış: ")
    if sec=="1": print(bakiye)
    elif sec=="2":
        t=float(input("Tutar: ")); bakiye-=t if t<=bakiye else 0
    else: break
