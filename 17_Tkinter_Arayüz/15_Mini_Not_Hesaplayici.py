# 17. Seviye - Tkinter Arayüz
# Örnek 15: Mini Not Hesaplayıcı

import tkinter as tk
p=tk.Tk(); e=tk.Entry(p); e.pack(); l=tk.Label(p); l.pack();
def kontrol():
    try: n=float(e.get()); l.config(text="Geçti" if n>=50 else "Kaldı")
    except ValueError: l.config(text="Hatalı giriş")
tk.Button(p,text="Kontrol",command=kontrol).pack(); p.mainloop()
