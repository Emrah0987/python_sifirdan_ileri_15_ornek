# 9. Seviye - Hata Yönetimi
# Örnek 14: Dosya Güvenli Okuma

try:
    with open("veri.txt",encoding="utf-8") as f: print(f.read())
except OSError as e:
    print("Dosya hatası:",e)
