# 15. Seviye - API ve JSON
# Örnek 5: Query Parametre

import requests
r=requests.get("https://httpbin.org/get",params={"ders":"python"},timeout=10)
print(r.json())
