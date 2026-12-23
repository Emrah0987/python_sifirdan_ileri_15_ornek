# 17. Seviye - Tkinter Arayüz
# Örnek 9: Radiobutton

import tkinter as tk
p=tk.Tk(); v=tk.StringVar(value="A"); tk.Radiobutton(p,text="A",variable=v,value="A").pack(); tk.Radiobutton(p,text="B",variable=v,value="B").pack(); p.mainloop()
