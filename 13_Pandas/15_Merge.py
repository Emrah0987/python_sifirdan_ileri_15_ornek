# 13. Seviye - Pandas
# Örnek 15: Merge

import pandas as pd
a=pd.DataFrame({"id":[1,2],"ad":["Ali","Ayşe"]}); b=pd.DataFrame({"id":[1,2],"not":[80,90]})
print(a.merge(b,on="id"))
