# 19. Seviye - Yapay Zekâ Başlangıcı
# Örnek 15: Model Kaydetme

from sklearn.linear_model import LinearRegression
import joblib
m=LinearRegression().fit([[1],[2],[3]],[2,4,6])
joblib.dump(m,"model.joblib")
print("model.joblib kaydedildi")
