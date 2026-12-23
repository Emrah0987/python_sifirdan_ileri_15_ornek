# 9. Seviye - Hata Yönetimi
# Örnek 12: Güvenli Input

while True:
    try:
        n=int(input("Tam sayı: ")); break
    except ValueError: print("Tekrar deneyin")
print(n)
