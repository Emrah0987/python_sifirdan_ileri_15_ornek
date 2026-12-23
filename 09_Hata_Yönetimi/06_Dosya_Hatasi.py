# 9. Seviye - Hata Yönetimi
# Örnek 6: Dosya Hatası

try:
    open("olmayan.txt")
except FileNotFoundError:
    print("Dosya bulunamadı")
