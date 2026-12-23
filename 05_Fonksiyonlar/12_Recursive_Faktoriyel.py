# 5. Seviye - Fonksiyonlar
# Örnek 12: Recursive Faktöriyel

def f(n):
    return 1 if n<=1 else n*f(n-1)
print(f(5))
