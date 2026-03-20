class Producto:
    def __init__(self, id_prod, nombre, precio, categoria):
        self.id_prod = id_prod
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
    
    def mostrar_detalle(self):
        return f"ID: {self.id_prod} | {self.nombre} (${self.precio}) - cat: {self.categoria}"
class Usuario:
    def __init__(self, nombre, puntos):
        self.nombre = nombre
        self.puntos = puntos
    def __str__(self):
        return f"Usuario: {self.nombre} (Puntos: {self.puntos})"
    
class Pelicula:
    def __init__(self, titulo, duracion):
        self.titulo = titulo
        self.duracion = duracion
    def __str__(self):
        return f"Pelicula: {self.titulo} | Duracion: {self.duracion}"
    