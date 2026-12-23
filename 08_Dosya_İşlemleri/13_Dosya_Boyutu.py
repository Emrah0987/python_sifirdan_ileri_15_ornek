# 8. Seviye - Dosya İşlemleri
# Örnek 13: Dosya Boyutu

from pathlib import Path
p=Path("ornek.txt")
if p.exists(): print(p.stat().st_size)
