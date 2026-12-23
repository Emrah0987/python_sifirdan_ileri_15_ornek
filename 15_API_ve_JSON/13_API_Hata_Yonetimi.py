# 15. Seviye - API ve JSON
# Örnek 13: API Hata Yönetimi

import requests
try:
    r=requests.get("https://api.github.com",timeout=5); r.raise_for_status(); print("OK")
except requests.RequestException as e:
    print("İstek hatası:",e)
