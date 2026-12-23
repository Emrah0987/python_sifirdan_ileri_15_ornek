# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 13: Iris Veri Seti

from sklearn.datasets import load_iris
data=load_iris()
print(data.data[:3]); print(data.target[:3])
