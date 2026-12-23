# 17. Seviye - Tkinter Arayüz
# Örnek 3: Button

import tkinter as tk
p=tk.Tk(); tk.Button(p,text="Tıkla",command=lambda: print("Tıklandı")).pack(); p.mainloop()
