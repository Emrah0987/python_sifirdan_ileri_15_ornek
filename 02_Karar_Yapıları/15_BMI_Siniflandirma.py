# 2. Seviye - Karar Yapıları
# Örnek 15: BMI Sınıflandırma

kg=float(input("Kilo: "))
b=float(input("Boy: "))
v=kg/b**2
if v<18.5: print("Zayıf")
elif v<25: print("Normal")
elif v<30: print("Fazla kilolu")
else: print("Obez")
