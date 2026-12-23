# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 15: Soyut Sınıf

from abc import ABC, abstractmethod
class Sekil(ABC):
    @abstractmethod
    def alan(self): pass
class Kare(Sekil):
    def __init__(self,a): self.a=a
    def alan(self): return self.a**2
print(Kare(4).alan())
