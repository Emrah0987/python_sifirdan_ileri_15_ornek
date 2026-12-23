# 14. Seviye - Grafik Çizme
# Örnek 9: Birden Fazla Çizgi

import matplotlib.pyplot as plt
x=[1,2,3]
plt.plot(x,[1,2,3],label="A"); plt.plot(x,[3,2,1],label="B"); plt.legend(); plt.show()
