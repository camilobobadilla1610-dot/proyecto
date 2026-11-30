import tkinter as tk
from tkinter import ttk

ventana = tk.Tk()
ventana.title("Eventos")

nombre = tk.StringVar(value="")
resultado = tk.StringVar(value="Escriba un nombre")

def mostrar(event=None):  # event es opcional para botón o teclado
    valor = nombre.get().strip()  # Recuperar texto actualizado
    resultado.set(f"Bienvenido, {valor}" if valor else "Ingrese un nombre")

campo = ttk.Entry(ventana, textvariable=nombre)
campo.pack(padx=20, pady=10)
campo.bind("<Return>", mostrar)  # Enter ejecuta mostrar

ttk.Button(ventana, text="Mostrar", command=mostrar).pack(pady=10)
ttk.Label(ventana, textvariable=resultado).pack(pady=10)
campo.focus_set()  # Ubicar el foco para escribir

ventana.mainloop()