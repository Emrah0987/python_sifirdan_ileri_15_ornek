# 3. Seviye - Döngüler
# Örnek 9: Asal Kontrol

n=int(input("Sayı: "))
asal=n>1
for i in range(2,int(n**0.5)+1):
    if n%i==0:
        asal=False; break
print("Asal" if asal else "Asal değil")
