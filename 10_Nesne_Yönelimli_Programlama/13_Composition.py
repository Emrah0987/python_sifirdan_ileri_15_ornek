# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 13: Composition

class Motor:
    def calis(self): return "Motor çalıştı"
class Araba:
    def __init__(self): self.motor=Motor()
print(Araba().motor.calis())
