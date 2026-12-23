# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 8: Property

class Urun:
    def __init__(self,fiyat): self._fiyat=fiyat
    @property
    def fiyat(self): return self._fiyat
print(Urun(100).fiyat)
