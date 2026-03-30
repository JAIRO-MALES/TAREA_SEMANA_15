import tkinter as tk
from tkinter import Listbox
from servicios.tarea_servicio import TareaServicio

class App:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")

        self.servicio = TareaServicio()

        # Entrada
        self.entry = tk.Entry(root)
        self.entry.pack()

        # Evento Enter
        self.entry.bind("<Return>", lambda e: self.agregar())

        # Botones
        tk.Button(root, text="Añadir Tarea", command=self.agregar).pack()
        tk.Button(root, text="Marcar Completada", command=self.completar).pack()
        tk.Button(root, text="Eliminar", command=self.eliminar).pack()

        # Lista
        self.lista = Listbox(root, width=60, height=15)
        self.lista.pack()

        # Doble clic
        self.lista.bind("<Double-1>", lambda e: self.completar())

    def refrescar(self):
        self.lista.delete(0, tk.END)
        for t in self.servicio.listar():
            texto = t.descripcion
            if t.completada:
                texto = "[Hecho] " + texto
            self.lista.insert(tk.END, f"{t.id}. {texto}")

    def obtener_id(self):
        seleccion = self.lista.curselection()
        if seleccion:
            texto = self.lista.get(seleccion[0])
            return int(texto.split(".")[0])

    def agregar(self):
        texto = self.entry.get()
        if texto:
            self.servicio.agregar(texto)
            self.entry.delete(0, tk.END)
            self.refrescar()

    def completar(self):
        id = self.obtener_id()
        if id:
            self.servicio.completar(id)
            self.refrescar()

    def eliminar(self):
        id = self.obtener_id()
        if id:
            self.servicio.eliminar(id)
            self.refrescar()
