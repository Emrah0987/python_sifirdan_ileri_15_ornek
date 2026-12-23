# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 9: Class Variable

class Ogrenci:
    sayi=0
    def __init__(self): Ogrenci.sayi+=1
Ogrenci(); Ogrenci(); print(Ogrenci.sayi)
