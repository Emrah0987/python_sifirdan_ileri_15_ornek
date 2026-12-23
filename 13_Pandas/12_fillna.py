# 13. Seviye - Pandas
# Örnek 12: fillna

import pandas as pd
import numpy as np
df=pd.DataFrame({"A":[1,np.nan,3]})
print(df.fillna(0))
