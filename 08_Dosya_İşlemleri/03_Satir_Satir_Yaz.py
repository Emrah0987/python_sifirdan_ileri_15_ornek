# 8. Seviye - Dosya İşlemleri
# Örnek 3: Satır Satır Yaz

satirlar=["Ali\n","Ayşe\n","Mehmet\n"]
with open("isimler.txt","w",encoding="utf-8") as f: f.writelines(satirlar)
