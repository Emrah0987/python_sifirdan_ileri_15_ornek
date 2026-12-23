# 13. Seviye - Pandas
# Örnek 8: Sıralama

import pandas as pd
df=pd.DataFrame({"Ad":["A","B"],"Not":[70,90]})
print(df.sort_values("Not",ascending=False))
