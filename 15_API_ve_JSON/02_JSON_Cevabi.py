# 15. Seviye - API ve JSON
# Örnek 2: JSON Cevabı

import requests
r=requests.get("https://api.github.com",timeout=10)
print(r.json())
