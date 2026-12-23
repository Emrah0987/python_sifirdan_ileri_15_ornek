# 7. Seviye - String İşlemleri
# Örnek 15: E-posta Kontrolü

mail=input("E-posta: ")
print("Geçerli görünüyor" if "@" in mail and "." in mail else "Hatalı")
