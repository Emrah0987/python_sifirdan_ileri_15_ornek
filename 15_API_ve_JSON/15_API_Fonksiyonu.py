# 15. Seviye - API ve JSON
# Örnek 15: API Fonksiyonu

import requests
def getir(url):
    r=requests.get(url,timeout=10); r.raise_for_status(); return r.json()
print(getir("https://api.github.com"))
