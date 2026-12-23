# 9. Seviye - Hata Yönetimi
# Örnek 2: ZeroDivisionError

try:
    print(10/int(input("Bölen: ")))
except ZeroDivisionError:
    print("Sıfıra bölünemez")
