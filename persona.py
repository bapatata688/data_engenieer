class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):
        return f"Hola, soy {self.nombre} y tengo {self.edad} años"

    def es_adulto(self):
        if self.edad >= 18:
            return f"Eres un adulto de {self.edad} años y tienes que pagar impuestos!"
        elif self.edad >= 12:
            return f"Eres un adolescente de {self.edad} años, tienes que estudiar!"
        elif self.edad >= 4:
            return f"Eres un niño de {self.edad} años"
        elif self.edad >= 0:
            return f"Eres un bebe de {self.edad} años"
        else:
            return f"{self.nombre}, usted todavia no ha nacido!"


nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))
print(Persona(nombre, edad).presentarse())
print(Persona(nombre, edad).es_adulto())
