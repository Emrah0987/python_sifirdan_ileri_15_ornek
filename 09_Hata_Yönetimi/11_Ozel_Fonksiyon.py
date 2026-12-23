# 9. Seviye - Hata Yönetimi
# Örnek 11: Özel Fonksiyon

def bol(a,b):
    try: return a/b
    except ZeroDivisionError: return None
print(bol(10,0))
