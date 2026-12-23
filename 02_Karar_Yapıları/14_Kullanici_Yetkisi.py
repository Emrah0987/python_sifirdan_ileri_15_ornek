# 2. Seviye - Karar Yapıları
# Örnek 14: Kullanıcı Yetkisi

rol=input("Rol: ").lower()
if rol=="admin": print("Tam yetki")
elif rol=="ogretmen": print("Düzenleme yetkisi")
else: print("Sadece görüntüleme")
