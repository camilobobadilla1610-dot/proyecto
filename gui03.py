import tkinter as tk
from tkinter import ttk

ventana = tk.Tk()
ventana.title("Formulario con grid")


marco = ttk.Frame(ventana, padding=16)
marco.grid(row=0, column=0, sticky="nsew")
        

ttk.Label(marco, text="Correo:").grid(
    row=0, column=0, padx=5, pady=6
)

correo = ttk.Entry(marco, width=28)
correo.grid(row=0, column=1, padx=5, pady=6)


ttk.Button(marco, text="Aceptar").grid(
    row=1, column=1, sticky="e"
)

ventana.mainloop()