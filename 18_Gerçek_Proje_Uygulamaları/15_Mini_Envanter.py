# 18. Seviye - Gerçek Proje Uygulamaları
# Örnek 15: Mini Envanter

env={}
while True:
    sec=input("e=ekle l=liste q=çık: ")
    if sec=="q": break
    if sec=="e": env[input("Ürün: ")]=int(input("Adet: "))
    elif sec=="l": print(env)
