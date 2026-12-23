# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 4: Öğrenci Sınıfı

class Ogrenci:
    def __init__(self,ad,notu): self.ad=ad; self.notu=notu
    def gecti_mi(self): return self.notu>=50
print(Ogrenci("Ali",70).gecti_mi())
