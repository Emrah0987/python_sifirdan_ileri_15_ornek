# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 12: __str__

class Urun:
    def __init__(self,ad): self.ad=ad
    def __str__(self): return self.ad
print(Urun("Kalem"))
