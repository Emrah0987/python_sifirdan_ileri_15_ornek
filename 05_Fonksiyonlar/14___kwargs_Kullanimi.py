# 5. Seviye - Fonksiyonlar
# Örnek 14: **kwargs Kullanımı

def bilgi(**veri):
    for k,v in veri.items(): print(k,v)
bilgi(ad="Ali",yas=20)
