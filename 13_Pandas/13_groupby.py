# 13. Seviye - Pandas
# Örnek 13: groupby

import pandas as pd
df=pd.DataFrame({"Sinif":["A","A","B"],"Not":[70,90,80]})
print(df.groupby("Sinif")["Not"].mean())
