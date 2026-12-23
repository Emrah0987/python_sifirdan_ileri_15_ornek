# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 7: Encapsulation

class Hesap:
    def __init__(self): self.__bakiye=0
    def yatir(self,x): self.__bakiye+=x
    def bakiye(self): return self.__bakiye
h=Hesap(); h.yatir(100); print(h.bakiye())
