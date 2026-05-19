import math

from hijas.Medico import Medico
from Sala import Sala
from hijas.Paciente import Paciente

class Hospital:
    def __init__(self, nombre: str, direccion: str, telefono: int):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono
        self.listado_medico = []
        self.listado_sala = []
        self.listado_paciente = []

    def agregar_sala(self, nueva_sala: Sala):
        self.listado_sala.append(nueva_sala)

    def agregar_medico(self, nuevo_medico: Medico):
        self.listado_medico.append(nuevo_medico)

    def agregar_paciente(self, nuevo_paciente: Paciente):
        self.listado_paciente.append(nuevo_paciente)

    # 1. Mostrar salas
    def show_salas(self):
        print("\n--- Listado de Salas ---")
        if not self.listado_sala:
            print("No hay salas registradas.")
        for sala in self.listado_sala:
            # Retorna el id y la cantidad de camas [cite: 44]
            print(f"ID Sala: {sala.id_sala} | Cantidad de camas: {sala.cant_camas}")

    # 2. Mostrar paciente
    def show_pacientes(self):
        print("\n--- Listado de Pacientes ---")
        if not self.listado_paciente:
            print("No hay pacientes registrados.")
        for pac in self.listado_paciente:
            # Retorna nombre, rut y edad [cite: 45]
            print(f"Nombre: {pac.nombre} | RUT: {pac.rut} | Edad: {pac.edad}")

    # 3. Mostrar médico
    def show_medicos(self):
        print("\n--- Listado de Médicos ---")
        if not self.listado_medico:
            print("No hay médicos registrados.")
        for med in self.listado_medico:
            # Retorna nombre, rut y edad [cite: 46]
            print(f"Nombre: {med.nombre} | RUT: {med.rut} | Edad: {med.edad}")

    # 4. Buscar por sala
    def buscar_sala(self, id_sala: int):
        # Se debe validar que el Id es valido [cite: 48]
        sala_encontrada = None
        for sala in self.listado_sala:
            if sala.id_sala == id_sala:
                sala_encontrada = sala
                break
        
        if sala_encontrada is None:
            print("Error: El ID de la sala no es válido o no existe.")
            return

        print(f"\n--- Sala {id_sala} encontrada ---")
        for pac in sala_encontrada.listado_paciente:
            # Buscar doctor tratante
            doc_tratante = "Ninguno"
            for med in self.listado_medico:
                for p_med in med.listado_paciente:
                    if p_med.rut == pac.rut:
                        doc_tratante = med.nombre
            
            # Retornar rut, nombre del paciente y del doctor tratante [cite: 47]
            print(f"RUT Paciente: {pac.rut} | Nombre: {pac.nombre} | Dr. Tratante: {doc_tratante}")

    # 5. Buscar por paciente
    def buscar_paciente(self, rut: str):
        # Se debe validar que el Rut este registrado [cite: 55]
        pac_encontrado = None
        for pac in self.listado_paciente:
            if pac.rut == rut:
                pac_encontrado = pac
                break
        
        if pac_encontrado is None:
            print("Error: El RUT del paciente no está registrado en el sistema.")
            return
        
        # Buscar ID Sala
        id_sala_asignada = "Sin sala"
        for sala in self.listado_sala:
            for p_sala in sala.listado_paciente:
                if p_sala.rut == rut:
                    id_sala_asignada = sala.id_sala
                    break
        
        # Buscar Doctor Tratante
        doc_tratante = "Sin doctor"
        for med in self.listado_medico:
            for p_med in med.listado_paciente:
                if p_med.rut == rut:
                    doc_tratante = med.nombre
                    break
        
        # Retornar id sala, rut, nombre paciente y doctor tratante [cite: 54]
        print(f"\nID Sala: {id_sala_asignada} | RUT: {pac_encontrado.rut} | Nombre: {pac_encontrado.nombre} | Dr. Tratante: {doc_tratante}")

    # 6. Buscar por médico
    def buscar_medico(self, rut: str):
        # Se debe validar que el Rut este registrado [cite: 57]
        med_encontrado = None
        for med in self.listado_medico:
            if med.rut == rut:
                med_encontrado = med
                break
        
        if med_encontrado is None:
            print("Error: El RUT del médico no está registrado.")
            return
        
        print(f"\n--- Pacientes del Doctor {med_encontrado.nombre} ---")
        for pac in med_encontrado.listado_paciente:
            # Buscar ID Sala del paciente
            id_sala_asignada = "Sin sala"
            for sala in self.listado_sala:
                for p_sala in sala.listado_paciente:
                    if p_sala.rut == pac.rut:
                        id_sala_asignada = sala.id_sala
                        break
            
            # Retornar id sala, rut, nombre paciente y doctor tratante [cite: 56]
            print(f"ID Sala: {id_sala_asignada} | RUT: {pac.rut} | Nombre: {pac.nombre} | Dr. Tratante: {med_encontrado.nombre}")

    # 7. Asignar paciente por médico
    def asignar_paciente_por_medico(self, rut_paciente: str, rut_medico: str):
        # Validar que el paciente esta registrado [cite: 58]
        pac_encontrado = None
        for pac in self.listado_paciente:
            if pac.rut == rut_paciente:
                pac_encontrado = pac
                break
        
        if pac_encontrado is None:
            print("Error: El paciente no está registrado.")
            return
            
        med_encontrado = None
        for med in self.listado_medico:
            if med.rut == rut_medico:
                med_encontrado = med
                break
                
        if med_encontrado is None:
            print("Error: El médico no está registrado.")
            return

        med_encontrado.asignar_paciente(pac_encontrado)
        print(f"Paciente {pac_encontrado.nombre} asignado correctamente al Dr. {med_encontrado.nombre}.")

    # 8. Asignar paciente por sala
    def asignar_paciente_por_sala(self, rut_paciente: str, id_sala: int):
        # Validar que el paciente esta registrado [cite: 59]
        pac_encontrado = None
        for pac in self.listado_paciente:
            if pac.rut == rut_paciente:
                pac_encontrado = pac
                break
        
        if pac_encontrado is None:
            print("Error: El paciente no está registrado.")
            return
            
        sala_encontrada = None
        for sala in self.listado_sala:
            if sala.id_sala == id_sala:
                sala_encontrada = sala
                break
                
        if sala_encontrada is None:
            print("Error: La sala no está registrada.")
            return

        # Validar disponibilidad en la cantidad de camas [cite: 59]
        if sala_encontrada.asignar_paciente(pac_encontrado):
            print(f"Paciente {pac_encontrado.nombre} ingresado correctamente a la sala {id_sala}.")
        else:
            print("Error: No hay disponibilidad de camas en esta sala.")


    # --- CONSULTAS A DESARROLLAR (MATEMÁTICAS) ---
    def ejecutar_consultas_matematicas(self):
        print("\n" + "="*50)
        print(" CONSULTAS DE ESTRUCTURAS DISCRETAS Y PROBABILIDAD ")
        print("="*50)
        
        # 1. Cuantos pacientes poseen al menos una asignacion [cite: 61]
        pacientes_asignados = []
        for pac in self.listado_paciente:
            tiene_asignacion = False
            # Revisar si esta en alguna sala
            for sala in self.listado_sala:
                for p in sala.listado_paciente:
                    if p.rut == pac.rut:
                        tiene_asignacion = True
            # Revisar si esta con algun medico
            for med in self.listado_medico:
                for p in med.listado_paciente:
                    if p.rut == pac.rut:
                        tiene_asignacion = True
                        
            if tiene_asignacion:
                pacientes_asignados.append(pac)
        
        print(f"1. Pacientes con al menos una asignación: {len(pacientes_asignados)}")

        # 2. Comités de 3 médicos si el comité debe contener al menos un médico cirujano [cite: 62]
        total_med = len(self.listado_medico)
        cirujanos = 0
        for med in self.listado_medico:
            if med.especialidad.lower() == "cirujano":
                cirujanos += 1
        no_cirujanos = total_med - cirujanos
        
        comites_totales = math.comb(total_med, 3) if total_med >= 3 else 0
        comites_sin_ciru = math.comb(no_cirujanos, 3) if no_cirujanos >= 3 else 0
        comites_validos = comites_totales - comites_sin_ciru
        
        print(f"2. Comités de 3 médicos (con al menos 1 cirujano): {comites_validos}")

        # 3. Cuantas asignaciones distintas de la forma (medico, paciente, sala) [cite: 63]
        total_medicos = len(self.listado_medico)
        total_pacientes = len(self.listado_paciente)
        total_salas = len(self.listado_sala)
        combinaciones = total_medicos * total_pacientes * total_salas
        print(f"3. Asignaciones distintas (medico, paciente, sala): {combinaciones}")

        # 4. Mostrar únicamente médicos o únicamente pacientes [cite: 64] -> (Principio Aditivo)
        print(f"4. Personas distintas si se visualiza únicamente médicos o pacientes: {total_medicos + total_pacientes}")

        # 5. Cantidad mínima de pacientes al ser distribuido en las salas [cite: 65] -> (Principio del Palomar)
        minimo_palomar = total_salas + 1 if total_salas > 0 else 0
        print(f"5. Cantidad mínima de pacientes (Principio del Palomar): {minimo_palomar}")

        # 6 y 7. Probabilidades [cite: 66, 67]
        cant_pacientes_con_medico = 0
        cant_pacientes_con_medico_y_sala = 0
        
        for pac in self.listado_paciente:
            tiene_medico = False
            tiene_sala = False
            
            for med in self.listado_medico:
                for p in med.listado_paciente:
                    if p.rut == pac.rut:
                        tiene_medico = True
                        
            for sala in self.listado_sala:
                for p in sala.listado_paciente:
                    if p.rut == pac.rut:
                        tiene_sala = True
                        
            if tiene_medico:
                cant_pacientes_con_medico += 1
            if tiene_medico and tiene_sala:
                cant_pacientes_con_medico_y_sala += 1

        prob_medico = (cant_pacientes_con_medico / total_pacientes) if total_pacientes > 0 else 0
        prob_condicional = (cant_pacientes_con_medico_y_sala / cant_pacientes_con_medico) if cant_pacientes_con_medico > 0 else 0
        
        print(f"6. Probabilidad de que un paciente tenga médico asignado: {prob_medico:.2f}")
        print(f"7. Prob. de que un paciente tenga sala sabiendo que ya posee médico: {prob_condicional:.2f}")