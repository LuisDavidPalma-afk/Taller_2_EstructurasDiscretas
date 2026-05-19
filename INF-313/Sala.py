from hijas.Paciente import Paciente

class Sala:
    def __init__(self, id_sala: int, cant_camas: int):
        self.id_sala = id_sala
        self.cant_camas = cant_camas
        self.listado_paciente = []

    def asignar_paciente(self, paciente: Paciente):
        if len(self.listado_paciente) < self.cant_camas:
            self.listado_paciente.append(paciente)
            return True
        return False

    def getter(self):
        return self.id_sala, self.cant_camas

    def setter(self, id_sala: int, cant_camas: int):
        self.id_sala = id_sala
        self.cant_camas = cant_camas

    def __str__(self):
        return f"Sala ID: {self.id_sala} | Camas: {self.cant_camas} | Ocupadas: {len(self.listado_paciente)}"