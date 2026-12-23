# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 14: Operator Overloading

class Nokta:
    def __init__(self,x): self.x=x
    def __add__(self,diger): return Nokta(self.x+diger.x)
a=Nokta(2)+Nokta(3); print(a.x)
