# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 4: Decision Tree

from sklearn.tree import DecisionTreeClassifier
X=[[20,1],[22,1],[50,0],[55,0]]; y=[0,0,1,1]
m=DecisionTreeClassifier(random_state=0).fit(X,y)
print(m.predict([[30,1]]))
