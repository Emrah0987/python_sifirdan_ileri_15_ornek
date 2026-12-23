# 9. Seviye - Hata Yönetimi
# Örnek 5: else Kullanımı

try:
    n=int(input("Sayı: "))
except ValueError:
    print("Hata")
else:
    print("Başarılı",n)
