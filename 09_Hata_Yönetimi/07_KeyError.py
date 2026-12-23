# 9. Seviye - Hata Yönetimi
# Örnek 7: KeyError

d={"a":1}
try: print(d["b"])
except KeyError: print("Anahtar yok")
