# 17. Seviye - Tkinter Arayüz
# Örnek 12: Messagebox

import tkinter as tk
from tkinter import messagebox
p=tk.Tk(); tk.Button(p,text="Bilgi",command=lambda:messagebox.showinfo("Bilgi","Merhaba")).pack(); p.mainloop()
