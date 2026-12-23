# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 3: KNN

from sklearn.neighbors import KNeighborsClassifier
X=[[1],[2],[8],[9]]; y=[0,0,1,1]
m=KNeighborsClassifier(n_neighbors=1).fit(X,y)
print(m.predict([[7]]))
