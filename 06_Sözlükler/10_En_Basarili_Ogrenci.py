# 6. Seviye - Sözlükler
# Örnek 10: En Başarılı Öğrenci

ogr=[{"ad":"A","not":70},{"ad":"B","not":95}]
print(max(ogr,key=lambda x:x["not"]))
