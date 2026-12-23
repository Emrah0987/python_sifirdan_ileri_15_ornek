# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 5: Logistic Regression

from sklearn.linear_model import LogisticRegression
X=[[1],[2],[3],[8],[9],[10]]; y=[0,0,0,1,1,1]
m=LogisticRegression().fit(X,y)
print(m.predict([[7]]))
