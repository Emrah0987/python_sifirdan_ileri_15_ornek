# 13. Seviye - Pandas
# Örnek 9: CSV Kaydet

import pandas as pd
df=pd.DataFrame({"Ad":["Ali"],"Not":[85]})
df.to_csv("ogrenci.csv",index=False,encoding="utf-8-sig")
