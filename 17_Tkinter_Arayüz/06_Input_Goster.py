# 17. Seviye - Tkinter Arayüz
# Örnek 6: Input Göster

import tkinter as tk
p=tk.Tk(); e=tk.Entry(p); e.pack(); l=tk.Label(p); l.pack(); tk.Button(p,text="Göster",command=lambda:l.config(text=e.get())).pack(); p.mainloop()
