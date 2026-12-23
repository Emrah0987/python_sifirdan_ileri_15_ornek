# 9. Seviye - Hata Yönetimi
# Örnek 15: Genel Exception

try:
    x=1/0
except Exception as e:
    print(type(e).__name__, e)
