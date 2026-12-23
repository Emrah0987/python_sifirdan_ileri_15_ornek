# 9. Seviye - Hata Yönetimi
# Örnek 1: ValueError

try:
    n=int(input("Sayı: "))
    print(n)
except ValueError:
    print("Geçersiz giriş")
