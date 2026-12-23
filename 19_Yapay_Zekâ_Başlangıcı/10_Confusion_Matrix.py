# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 10: Confusion Matrix

from sklearn.metrics import confusion_matrix
y=[1,0,1,1]; p=[1,0,0,1]
print(confusion_matrix(y,p))
