# 15. Seviye - API ve JSON
# Örnek 3: Header Okuma

import requests
r=requests.get("https://api.github.com",timeout=10)
print(r.headers.get("content-type"))
