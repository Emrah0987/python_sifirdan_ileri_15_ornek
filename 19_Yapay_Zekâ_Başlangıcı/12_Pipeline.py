# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 12: Pipeline

from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
X=[[1],[2],[9],[10]]; y=[0,0,1,1]
m=make_pipeline(StandardScaler(),LogisticRegression()).fit(X,y)
print(m.predict([[8]]))
