# 15. Seviye - API ve JSON
# Örnek 4: Timeout

import requests
try:
    requests.get("https://api.github.com",timeout=1)
    print("Başarılı")
except requests.Timeout:
    print("Zaman aşımı")
