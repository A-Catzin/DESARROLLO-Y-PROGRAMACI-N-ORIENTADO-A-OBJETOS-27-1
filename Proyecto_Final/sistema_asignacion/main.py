import sys

from Asignacion import Asignacion
from Coordinador import Coordinador
from Docente import Docente
from ErrorAsignacion import ErrorAsignacion
from Grupo import Grupo


def crear_datos():
    coord_isc = Coordinador("Eslivet Aguilar", "eslivet@uni.edu.mx", "Ing. Sistemas")
    coord_adm = Coordinador("Brayan Sayas", "brayan@uni.edu.mx", "Administración")
    doc1 = Docente("Carlos Hernández", "carlos@uni.edu.mx", ["Programación", "Bases de Datos"], 10)
    doc2 = Docente("Elena Torres", "elena@uni.edu.mx", ["Redes"], 12)
    g7a = Grupo("ISC-7A", "Ing. Sistemas")
    g7b = Grupo("ISC-7B", "Ing. Sistemas")
    return coord_isc, coord_adm, doc1, doc2, g7a, g7b


def ver_personal(lista):
    print("\nPersonal y permisos")
    for p in lista:
        print(p.describir())
        print("  Permisos:", ", ".join(p.obtener_permisos()))


def ejecutar_demo():
    coord_isc, coord_adm, doc1, doc2, g7a, g7b = crear_datos()
    ver_personal([coord_isc, doc1, doc2])

    print("\nValidaciones con raise")
    for prueba in (lambda: setattr(doc1, "correo", "mal_formato"), lambda: setattr(doc1, "horas_maximas", -4)):
        try:
            prueba()
        except ValueError as e:
            print("Error:", e)

    print("\nAsignaciones válidas")
    a1 = g7a.asignar(coord_isc, "POO", "Programación", 6, doc1, "Lunes", "08:00-10:00", "Lab 1", 1)
    a2 = g7a.asignar(coord_isc, "Bases de Datos", "Bases de Datos", 4, doc1, "Lunes", "08:00-10:00", "Lab 1", 2)
    print(a1)
    print(a2)
    print(f"Carga actual de {doc1.nombre}: {doc1.horas_asignadas}/{doc1.horas_maximas} h")

    print("\nSobrecarga de operadores")
    a_sin_mod = Asignacion("Redes", 4, doc2, "Lunes", "08:00-10:00", "Aula 2")
    print(f"Choque M1 vs M2 (a1 == a2): {a1 == a2}")
    print(f"Choque M1 vs Sin módulo (a1 == a_sin_mod): {a1 == a_sin_mod}")
    print(f"Suma semanal (a1 + a2): {a1 + a2} h")
    print(f"Total 14 semanas (a1 * 14): {a1 * 14} h")

    print("\nErrores de negocio controlados")
    g7b.estado = "final"
    casos_error = [
        lambda: g7a.asignar(coord_isc, "Redes", "Redes", 4, doc2, "Lunes", "08:00-10:00", "Aula 1", 1),
        lambda: g7a.asignar(coord_isc, "Redes", "Redes", 4, doc1, "Martes", "10:00-12:00", "Aula 2"),
        lambda: g7a.asignar(coord_isc, "Estructuras", "Programación", 4, doc1, "Martes", "10:00-12:00", "Aula 2"),
        lambda: g7a.asignar(coord_adm, "POO", "Programación", 4, doc1, "Jueves", "08:00-10:00", "Aula 1"),
        lambda: g7b.asignar(coord_isc, "Redes", "Redes", 4, doc2, "Viernes", "08:00-10:00", "Aula 1"),
    ]
    for intento in casos_error:
        try:
            intento()
        except ErrorAsignacion as e:
            print("Error:", e)

    print("\nCancelación e historial")
    print("Cancelada:", g7a.cancelar(coord_isc, "Bases de Datos"))
    print(f"Carga libre de {doc1.nombre}: {doc1.horas_asignadas}/{doc1.horas_maximas} h")
    print("Reasignada:", g7a.asignar(coord_isc, "Bases de Datos", "Bases de Datos", 4, doc1, "Lunes", "08:00-10:00", "Lab 2", 2))
    print(f"Movimientos en historial: {len(g7a.historial())} | Horas activas: {g7a.horas_totales()} h")


def menu():
    coord_isc, _, doc1, doc2, g7a, _ = crear_datos()
    docentes = [doc1, doc2]

    while True:
        print("\nSistema de asignación de clases")
        print("1. Ejecutar demo")
        print("2. Ver personal")
        print("3. Ver horario e historial")
        print("4. Asignar clase")
        print("5. Cancelar clase")
        print("0. Salir")

        try:
            op = input("Opción: ").strip()
        except (EOFError, KeyboardInterrupt):
            break

        if op == "1":
            ejecutar_demo()
        elif op == "2":
            ver_personal([coord_isc, doc1, doc2])
        elif op == "3":
            print(f"\n{g7a} - Horas activas: {g7a.horas_totales()} h")
            for item in g7a.historial():
                print(" ", item)
        elif op == "4":
            try:
                materia = input("Materia: ")
                perfil = input("Perfil requerido: ")
                horas = int(input("Horas semanales: "))
                idx = int(input("Docente (1=Carlos, 2=Elena): ")) - 1
                if idx not in (0, 1):
                    raise ValueError("Docente inválido.")
                dia = input("Día: ")
                hora = input("Horario (ej. 08:00-10:00): ")
                aula = input("Aula: ")
                mod_txt = input("Módulo (1, 2 o vacío): ").strip()
                modulo = int(mod_txt) if mod_txt else None
                print("Guardada:", g7a.asignar(coord_isc, materia, perfil, horas, docentes[idx], dia, hora, aula, modulo))
            except (ValueError, ErrorAsignacion) as e:
                print("Error:", e)
        elif op == "5":
            try:
                print("Cancelada:", g7a.cancelar(coord_isc, input("Materia a cancelar: ")))
            except ErrorAsignacion as e:
                print("Error:", e)
        elif op == "0":
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    if "--demo" in sys.argv:
        ejecutar_demo()
    else:
        menu()
