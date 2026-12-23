# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 1: Linear Regression

from sklearn.linear_model import LinearRegression
X=[[1],[2],[3],[4]]; y=[10,20,30,40]
m=LinearRegression().fit(X,y)
print(m.predict([[5]]))
