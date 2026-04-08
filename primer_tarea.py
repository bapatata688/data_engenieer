class persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad


class yo_merengues(persona):
    def saludar(self):
        print(f"hola, soy {self.nombre} y tengo {self.edad} años")


yo = yo_merengues(input("nombre: "), input("edad: ")).saludar()
