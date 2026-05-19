from padre.Persona import Persona

class Paciente(Persona):
    def __init__(self, rut: str, nombre: str, edad: int, direccion: str, telefono: str):
        super().__init__(rut, nombre, edad)
        self.direccion = direccion
        self.telefono = telefono

    def getter(self):
        return super().getter() + (self.direccion, self.telefono)

    def setter(self, rut: str, nombre: str, edad: int, direccion: str, telefono: str):
        super().setter(rut, nombre, edad)
        self.direccion = direccion
        self.telefono = telefono

    def __str__(self):
        return f"Paciente: {self.nombre} | RUT: {self.rut} | Edad: {self.edad}"