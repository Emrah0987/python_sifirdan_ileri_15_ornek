# 8. Seviye - Dosya İşlemleri
# Örnek 10: JSON Yazma

import json
veri={"ad":"Ali","not":90}
with open("veri.json","w",encoding="utf-8") as f: json.dump(veri,f,ensure_ascii=False,indent=2)
