# 10. Seviye - Nesne Yönelimli Programlama
# Örnek 6: Kalıtım

class Hayvan:
    def ses(self): print("Ses")
class Kedi(Hayvan):
    def ses(self): print("Miyav")
Kedi().ses()
