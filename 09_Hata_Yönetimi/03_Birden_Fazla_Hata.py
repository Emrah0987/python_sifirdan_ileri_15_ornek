# 9. Seviye - Hata Yönetimi
# Örnek 3: Birden Fazla Hata

try:
    a=int(input("a: ")); b=int(input("b: ")); print(a/b)
except ValueError: print("Sayı giriniz")
except ZeroDivisionError: print("Sıfır olamaz")
