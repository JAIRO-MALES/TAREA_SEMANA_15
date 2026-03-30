from modelos.tarea import Tarea

class TareaServicio:
    def __init__(self):
        self.tareas = []
        self.contador = 0

    def agregar(self, descripcion):
        self.contador += 1
        tarea = Tarea(self.contador, descripcion)
        self.tareas.append(tarea)

    def completar(self, id):
        for t in self.tareas:
            if t.id == id:
                t.completada = True

    def eliminar(self, id):
        self.tareas = [t for t in self.tareas if t.id != id]

    def listar(self):
        return self.tareas
