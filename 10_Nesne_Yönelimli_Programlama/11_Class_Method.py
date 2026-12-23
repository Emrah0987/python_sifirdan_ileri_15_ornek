# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 11: Class Method

class Kisi:
    tur="İnsan"
    @classmethod
    def turu(cls): return cls.tur
print(Kisi.turu())
