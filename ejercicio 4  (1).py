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


# Subclase: Cajero (PRECIO UNO)
class Cajero(Persona):
    def __init__(self, nombre, apellido, edad, direccion, turno, tienda):
        super().__init__(nombre, apellido, edad, direccion)
        self.turno = turno
        self.tienda = tienda

    def saludar(self):
        return f"Hola, soy {self.nombre} {self.apellido}, cajero en PRECIO UNO ({self.tienda}), trabajo en el turno {self.turno}."


# Creamos objeto
cajero1 = Cajero("María", "Lopez", 30, "Ate - Lima", "Mañana", "PRECIO UNO Huaycán")

# Mostrar datos
print(cajero1.saludar())
