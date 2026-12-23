# 17. Seviye - Tkinter Arayüz
# Örnek 5: Label Güncelleme

import tkinter as tk
p=tk.Tk(); l=tk.Label(p,text="Bekliyor"); l.pack(); tk.Button(p,text="Değiştir",command=lambda:l.config(text="Değişti")).pack(); p.mainloop()
