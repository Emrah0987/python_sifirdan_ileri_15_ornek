# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 6: KMeans

from sklearn.cluster import KMeans
X=[[1,1],[1,2],[8,8],[9,8]]
m=KMeans(n_clusters=2,random_state=0,n_init=10).fit(X)
print(m.labels_)
