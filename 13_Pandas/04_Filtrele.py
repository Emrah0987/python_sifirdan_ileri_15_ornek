# 13. Seviye - Pandas
# Örnek 4: Filtrele

import pandas as pd
df=pd.DataFrame({"Not":[40,60,80]})
print(df[df["Not"]>=50])
