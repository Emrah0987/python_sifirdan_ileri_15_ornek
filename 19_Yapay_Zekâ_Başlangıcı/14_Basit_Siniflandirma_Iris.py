# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 14: Basit Sınıflandırma Iris

from sklearn.datasets import load_iris
from sklearn.tree import DecisionTreeClassifier
d=load_iris(); m=DecisionTreeClassifier(random_state=0).fit(d.data,d.target)
print(m.predict([d.data[0]]))
