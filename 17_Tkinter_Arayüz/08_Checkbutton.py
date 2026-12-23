# 17. Seviye - Tkinter Arayüz
# Örnek 8: Checkbutton

import tkinter as tk
p=tk.Tk(); v=tk.BooleanVar(); tk.Checkbutton(p,text="Kabul ediyorum",variable=v).pack(); tk.Button(p,text="Durum",command=lambda:print(v.get())).pack(); p.mainloop()
