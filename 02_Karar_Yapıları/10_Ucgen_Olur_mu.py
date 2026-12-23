# 2. Seviye - Karar Yapıları
# Örnek 10: Üçgen Olur mu

a,b,c=map(float,input("Kenarlar: ").split())
if a+b>c and a+c>b and b+c>a: print("Üçgen olur")
else: print("Olmaz")
