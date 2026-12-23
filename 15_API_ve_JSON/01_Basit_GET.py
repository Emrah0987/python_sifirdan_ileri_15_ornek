# 15. Seviye - API ve JSON
# Örnek 1: Basit GET

import requests
r=requests.get("https://api.github.com",timeout=10)
print(r.status_code)
