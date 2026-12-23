# 15. Seviye - API ve JSON
# Örnek 7: Status Kontrol

import requests
r=requests.get("https://api.github.com",timeout=10)
if r.ok: print("Başarılı")
