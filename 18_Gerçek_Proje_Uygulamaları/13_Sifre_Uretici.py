# 18. Seviye - Gerçek Proje Uygulamaları
# Örnek 13: Şifre Üretici

import random,string
uzunluk=12
karakter=string.ascii_letters+string.digits
print("".join(random.choice(karakter) for _ in range(uzunluk)))
