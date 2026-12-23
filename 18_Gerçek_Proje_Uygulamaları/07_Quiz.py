# 18. Seviye - Gerçek Proje Uygulamaları
# Örnek 7: Quiz

sorular=[("2+2?","4"),("Python geliştiricisi?","Guido")]
p=0
for s,c in sorular:
    if input(s+" ").strip().lower()==c.lower(): p+=1
print("Puan:",p)
