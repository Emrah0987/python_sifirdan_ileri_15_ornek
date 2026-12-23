# 6. Seviye - Sözlükler
# Örnek 11: Kelime Frekansı

metin="python python veri kod"
f={}
for k in metin.split(): f[k]=f.get(k,0)+1
print(f)
