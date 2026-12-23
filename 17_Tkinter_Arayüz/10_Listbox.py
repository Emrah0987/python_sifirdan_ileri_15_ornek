# 17. Seviye - Tkinter Arayüz
# Örnek 10: Listbox

import tkinter as tk
p=tk.Tk(); l=tk.Listbox(p); [l.insert(tk.END,x) for x in ["Ali","Ayşe","Mehmet"]]; l.pack(); p.mainloop()
