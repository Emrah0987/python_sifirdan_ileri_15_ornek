# 15. Seviye - API ve JSON
# Örnek 6: POST

import requests
r=requests.post("https://httpbin.org/post",json={"ad":"Ali"},timeout=10)
print(r.json())
