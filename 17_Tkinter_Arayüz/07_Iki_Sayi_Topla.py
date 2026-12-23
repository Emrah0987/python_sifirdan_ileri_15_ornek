# 17. Seviye - Tkinter Arayüz
# Örnek 7: İki Sayı Topla

import tkinter as tk
p=tk.Tk(); e1=tk.Entry(p); e2=tk.Entry(p); l=tk.Label(p); e1.pack(); e2.pack(); l.pack();
def topla(): l.config(text=str(float(e1.get())+float(e2.get())))
tk.Button(p,text="Topla",command=topla).pack(); p.mainloop()
