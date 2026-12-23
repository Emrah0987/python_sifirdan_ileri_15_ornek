# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 5: Araba Sınıfı

class Araba:
    def __init__(self,marka): self.marka=marka; self.hiz=0
    def hizlan(self): self.hiz+=10
a=Araba("Toyota"); a.hizlan(); print(a.hiz)
