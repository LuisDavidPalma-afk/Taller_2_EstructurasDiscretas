class Persona:
    def __init__(self, rut: str, nombre: str, edad: int):
        self.rut = rut
        self.nombre = nombre
        self.edad = edad

    def getter(self):
        return self.rut, self.nombre, self.edad

    def setter(self, rut_nuevo: str, nombre_nuevo: str, edad_nueva: int):
        self.rut = rut_nuevo
        self.nombre = nombre_nuevo
        self.edad = edad_nueva