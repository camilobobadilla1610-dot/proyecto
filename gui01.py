import tkinter as tk 
from tkinter import messagebox, ttk

ventana = tk.Tk()
ventana.title("Mi primera aplicación")
ventana.geometry("350x200")


def saludar():
    messagebox.showinfo("Saludo", "¡Bienvenido a Python")


etiqueta = ttk.Label(
    ventana,
    text="Aprendiendo Tkinter"
)
etiqueta.pack(pady=20)

boton = ttk.Button(
    ventana,
    text="Saludar",
    command=saludar
)
boton.pack(pady=10)

ventana.mainloop()