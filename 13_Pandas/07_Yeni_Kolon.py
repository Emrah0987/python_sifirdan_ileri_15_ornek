# 13. Seviye - Pandas
# Örnek 7: Yeni Kolon

import pandas as pd
df=pd.DataFrame({"Not":[70,40]})
df["Durum"]=df["Not"]>=50
print(df)
