# 15. Seviye - API ve JSON
# Örnek 14: User-Agent

import requests
r=requests.get("https://httpbin.org/headers",headers={"User-Agent":"PythonDersi"},timeout=10)
print(r.json())
