# 15. Seviye - API ve JSON
# Örnek 8: raise_for_status

import requests
r=requests.get("https://api.github.com",timeout=10)
r.raise_for_status(); print("Hata yok")
