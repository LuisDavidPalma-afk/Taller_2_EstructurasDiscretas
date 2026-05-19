from Hospital import Hospital
from Sala import Sala
from hijas.Medico import Medico
from hijas.Paciente import Paciente

def main():
    hospital = Hospital("Hospital UCM", "Calle 123", 987654321)

    while True:
        print("\n--- MENÚ ---")
        print("1) Crear sala\n2) Crear médico\n3) Crear paciente\n4) Ver salas\n5) Ver médicos\n6) Ver pacientes\n7) Buscar por sala\n8) Buscar por médico\n9) Buscar por paciente\n10) Asignar paciente por médico\n11) Asignar paciente por sala\n12) Consultas Matemáticas\n13) Salir")
        opcion = input("Seleccione: ")

        if opcion == '1':
            hospital.agregar_sala(Sala(int(input("ID Sala: ")), int(input("Camas: "))))
        elif opcion == '2':
            hospital.agregar_medico(Medico(input("RUT: "), input("Nombre: "), int(input("Edad: ")), input("Especialidad: ")))
        elif opcion == '3':
            hospital.agregar_paciente(Paciente(input("RUT: "), input("Nombre: "), int(input("Edad: ")), input("Dirección: "), input("Teléfono: ")))
        elif opcion == '4': hospital.show_salas()
        elif opcion == '5': hospital.show_medicos()
        elif opcion == '6': hospital.show_pacientes()
        elif opcion == '7': hospital.buscar_sala(int(input("ID Sala: ")))
        elif opcion == '8': hospital.buscar_medico(input("RUT Médico: "))
        elif opcion == '9': hospital.buscar_paciente(input("RUT Paciente: "))
        elif opcion == '10': hospital.asignar_paciente_por_medico(input("RUT Paciente: "), input("RUT Médico: "))
        elif opcion == '11': hospital.asignar_paciente_por_sala(input("RUT Paciente: "), int(input("ID Sala: ")))
        elif opcion == '12': hospital.ejecutar_consultas_matematicas()
        elif opcion == '13': break

if __name__ == "__main__":
    main()