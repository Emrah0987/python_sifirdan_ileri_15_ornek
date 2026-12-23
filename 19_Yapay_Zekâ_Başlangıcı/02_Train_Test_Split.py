# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 2: Train Test Split

from sklearn.model_selection import train_test_split
X=[[i] for i in range(20)]; y=[i*2 for i in range(20)]
Xtr,Xte,ytr,yte=train_test_split(X,y,test_size=.2,random_state=42)
print(len(Xtr),len(Xte))
