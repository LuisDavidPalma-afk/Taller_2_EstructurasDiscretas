from padre.Persona import Persona
from hijas.Paciente import Paciente

class Medico(Persona):
    def __init__(self, rut: str, nombre: str, edad: int, especialidad: str):
        super().__init__(rut, nombre, edad)
        self.especialidad = especialidad
        self.listado_paciente = []

    def asignar_paciente(self, paciente: Paciente):
        self.listado_paciente.append(paciente)

    def getter(self):
        return super().getter() + (self.especialidad,)

    def setter(self, rut: str, nombre: str, edad: int, especialidad: str):
        super().setter(rut, nombre, edad)
        self.especialidad = especialidad

    def __str__(self):
        return f"Médico: {self.nombre} | RUT: {self.rut} | Especialidad: {self.especialidad}"