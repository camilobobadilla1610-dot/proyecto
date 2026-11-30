import tkinter as tk
from tkinter import ttk, filedialog

raiz = tk.Tk()  # Ventana principal

def abrir_ayuda():
    ayuda = tk.Toplevel(raiz)  # Crear ventana secundaria
    ayuda.title("Ayuda")  # Establecer el título de la ventana de ayuda
    ttk.Label(ayuda, text="Use el botón para seleccionar un archivo").pack(padx=15, pady=15)  # Empaquetar la etiqueta de ayuda con margen

def seleccionar():
    ruta = filedialog.askopenfilename(title="Seleccionar archivo")  # Abrir cuadro de diálogo para seleccionar un archivo
    if ruta:  # Una cancelación no selecciona archivo
        etiqueta.configure(text=ruta)  # Cambiar el texto de la etiqueta para mostrar la ruta del archivo seleccionado

ttk.Button(raiz, text="Ayuda", command=abrir_ayuda).pack(pady=8)  # Botón para abrir la ventana de ayuda
ttk.Button(raiz, text="Abrir archivo", command=seleccionar).pack(pady=8)  # Botón para abrir el cuadro de diálogo de selección de archivo

etiqueta = ttk.Label(raiz, text="Sin archivo")  # Etiqueta para mostrar la ruta del archivo seleccionado
etiqueta.pack(pady=8)  # Empaquetar la etiqueta para mostrar la ruta del archivo seleccionado

raiz.mainloop()