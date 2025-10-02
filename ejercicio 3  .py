from abc import ABC, abstractmethod

# Clase abstracta (Persona)
class Persona(ABC):
    def __init__(self, nombre, apellido, edad, direccion):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad 
        self.direccion = direccion

    @abstractmethod
    def saludar(self):
        pass


# Subclase: Profesor
class Profesor(Persona):
    def __init__(self, nombre, apellido, edad, direccion, materia, experiencia):
        super().__init__(nombre, apellido, edad, direccion)
        self.materia = materia
        self.experiencia = experiencia

    def saludar(self):
        return f"Hola, soy el profesor {self.nombre} {self.apellido}, enseño {self.materia} y tengo {self.experiencia} años de experiencia."


# Crear objeto
objeto1 = Profesor("rody", "Ramirez", 40, "ayacucho", "Matemáticas", 10)

# Mostrar datos
print(objeto1.saludar())
