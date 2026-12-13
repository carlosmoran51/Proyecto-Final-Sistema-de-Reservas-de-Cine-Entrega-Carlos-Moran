
# ============================================================
# CineMax - Sistema de Reservas
# Proyecto Final 2026 T4 Introduccion a Python - ITLA
# ============================================================

DIAS = [
    "Lunes", "Martes", "Miércoles", "Jueves",
    "Viernes", "Sábado", "Domingo"
]

FILAS = ["A", "B", "C", "D", "E"]
COLUMNAS = 6
TOTAL_ASIENTOS = len(FILAS) * COLUMNAS

CARTELERA = {
    "Lunes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "2:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "4:30 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 3, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "5:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 5, "horario": "8:00 pm", "formato": "CXC"},
    ],
    "Martes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "5:00 pm", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 1, "horario": "7:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 5, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:00 pm", "formato": "Normal"},
    ],
    "Miércoles": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "2:30 pm", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "7:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 2, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "8:30 pm", "formato": "4DX"},
    ],
    "Jueves": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 2, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 3, "horario": "3:30 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 4, "horario": "8:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "2:00 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 5, "horario": "5:30 pm", "formato": "CXC"},
    ],
    "Viernes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 5, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 4, "horario": "7:00 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "5:30 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 3, "horario": "9:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 2, "horario": "2:30 pm", "formato": "4DX"},
    ],
    "Sábado": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 5, "horario": "8:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "4:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "7:30 pm", "formato": "CXC"},
    ],
    "Domingo": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "2:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "7:00 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "8:30 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
    ],
}

# Cada función tiene su propia matriz de asientos.
ASIENTOS = {}
RESERVAS = {}


def clave_funcion(dia, funcion):
    """Genera una clave única para cada función."""
    return (dia, funcion["sala"], funcion["horario"])


def inicializar_asientos():
    """Crea una matriz independiente de 5 x 6 para cada función."""
    for dia, funciones in CARTELERA.items():
        for funcion in funciones:
            clave = clave_funcion(dia, funcion)
            ASIENTOS[clave] = [
                ["."] * COLUMNAS for _ in FILAS
            ]
            RESERVAS[clave] = {}


def obtener_dia():
    """Solicita y valida un día de la semana."""
    print("\nDÍAS DE LA SEMANA")
    for numero, dia in enumerate(DIAS, start=1):
        print(f"{numero}. {dia}")

    opcion = input("Seleccione el día (1-7): ").strip()

    if not opcion.isdigit():
        print("Error: debe introducir un número.")
        return None

    numero = int(opcion)

    if numero < 1 or numero > 7:
        print("Error: día fuera del rango.")
        return None

    return DIAS[numero - 1]


def mostrar_cartelera(dia):
    """Muestra las cinco funciones de un día."""
    print(f"\n{'=' * 90}")
    print(f" CARTELERA CINEMAX - {dia.upper()}")
    print("=" * 90)

    for numero, funcion in enumerate(CARTELERA[dia], start=1):
        print(
            f"{numero}. {funcion['pelicula']}\n"
            f"   Sala: {funcion['sala']} | "
            f"Horario: {funcion['horario']} | "
            f"Formato: {funcion['formato']}"
        )
        print("-" * 90)


def seleccionar_funcion():
    """Permite seleccionar una función válida de la cartelera."""
    dia = obtener_dia()

    if dia is None:
        return None, None

    mostrar_cartelera(dia)

    opcion = input(
        "\nSeleccione el número de la función (1-5): "
    ).strip()

    if not opcion.isdigit():
        print("Error: debe introducir un número.")
        return None, None

    numero = int(opcion)

    if numero < 1 or numero > 5:
        print("Error: función fuera del rango.")
        return None, None

    funcion = CARTELERA[dia][numero - 1]
    return dia, funcion


def mostrar_asientos(dia, funcion):
    """Muestra la matriz de asientos de una función."""
    clave = clave_funcion(dia, funcion)
    matriz = ASIENTOS[clave]

    print("\n" + "=" * 55)
    print("              PANTALLA")
    print("=" * 55)
    print(f"Película: {funcion['pelicula']}")
    print(f"Día: {dia} | Sala: {funcion['sala']}")
    print(f"Horario: {funcion['horario']} | Formato: {funcion['formato']}")
    print()

    print("       " + "   ".join(str(i) for i in range(1, 7)))

    for indice, fila in enumerate(matriz):
        print(f"   {FILAS[indice]}   " + "   ".join(fila))

    print("\nLeyenda: . = Libre | X = Ocupado")


def convertir_asiento(asiento):
    """Convierte una posición como C3 en índices de la matriz."""
    asiento = asiento.strip().upper()

    if len(asiento) != 2:
        return None

    fila = asiento[0]
    columna = asiento[1]

    if fila not in FILAS or not columna.isdigit():
        return None

    numero_columna = int(columna)

    if numero_columna < 1 or numero_columna > COLUMNAS:
        return None

    return FILAS.index(fila), numero_columna - 1


def reservar_asiento():
    """Registra una reserva validando el asiento."""
    dia, funcion = seleccionar_funcion()

    if funcion is None:
        return

    clave = clave_funcion(dia, funcion)
    mostrar_asientos(dia, funcion)

    asiento = input("\nIntroduzca el asiento (ejemplo C3): ")
    posicion = convertir_asiento(asiento)

    if posicion is None:
        print("Error: el asiento indicado no existe.")
        return

    fila, columna = posicion

    if ASIENTOS[clave][fila][columna] == "X":
        print("Error: este asiento ya está ocupado.")
        return

    nombre = input("Nombre de la persona que reserva: ").strip()

    if not nombre:
        print("Error: el nombre no puede estar vacío.")
        return

    ASIENTOS[clave][fila][columna] = "X"
    RESERVAS[clave][asiento.strip().upper()] = nombre

    print("\n¡RESERVA REALIZADA CON ÉXITO!")
    print(f"Cliente: {nombre}")
    print(f"Asiento: {asiento.strip().upper()}")
    print(f"Película: {funcion['pelicula']}")
    print(f"Formato: {funcion['formato']}")
    print(f"Sala: {funcion['sala']} | Día: {dia}")


def cancelar_reserva():
    """Cancela una reserva existente y libera el asiento."""
    dia, funcion = seleccionar_funcion()

    if funcion is None:
        return

    clave = clave_funcion(dia, funcion)
    mostrar_asientos(dia, funcion)

    asiento = input("\nIntroduzca el asiento que desea cancelar: ")
    posicion = convertir_asiento(asiento)

    if posicion is None:
        print("Error: el asiento indicado no existe.")
        return

    fila, columna = posicion

    if ASIENTOS[clave][fila][columna] == ".":
        print("Error: este asiento ya está libre.")
        return

    ASIENTOS[clave][fila][columna] = "."
    nombre = RESERVAS[clave].pop(asiento.strip().upper(), "No registrado")

    print("\n¡RESERVA CANCELADA!")
    print(f"Asiento liberado: {asiento.strip().upper()}")
    print(f"Reserva a nombre de: {nombre}")
    print(f"Película: {funcion['pelicula']}")


def ver_disponibilidad():
    """Muestra los asientos libres y ocupados de las cinco funciones."""
    dia = obtener_dia()

    if dia is None:
        return

    print(f"\n{'=' * 85}")
    print(f" DISPONIBILIDAD DE CINEMAX - {dia.upper()}")
    print("=" * 85)

    total_libres = 0
    total_ocupados = 0

    for funcion in CARTELERA[dia]:
        clave = clave_funcion(dia, funcion)
        ocupados = sum(
            asiento == "X"
            for fila in ASIENTOS[clave]
            for asiento in fila
        )
        libres = TOTAL_ASIENTOS - ocupados
        porcentaje = (ocupados / TOTAL_ASIENTOS) * 100

        total_libres += libres
        total_ocupados += ocupados

        print(f"\nPelícula: {funcion['pelicula']}")
        print(
            f"Sala {funcion['sala']} | {funcion['horario']} | "
            f"{funcion['formato']}"
        )
        print(f"Asientos libres: {libres}")
        print(f"Asientos ocupados: {ocupados}")
        print(f"Ocupación: {porcentaje:.2f}%")

    total = total_libres + total_ocupados
    porcentaje_general = (total_ocupados / total) * 100

    print("\n" + "=" * 85)
    print("RESUMEN GENERAL DEL DÍA")
    print(f"Total de asientos: {total}")
    print(f"Libres: {total_libres}")
    print(f"Ocupados: {total_ocupados}")
    print(f"Ocupación general: {porcentaje_general:.2f}%")
    print("=" * 85)


def mostrar_menu():
    """Muestra el menú principal del sistema."""
    print("\n===== CineMax - Sistema de Reservas =====")
    print("1. Ver cartelera de un día")
    print("2. Mostrar asientos de una función")
    print("3. Reservar asiento")
    print("4. Cancelar reserva")
    print("5. Ver disponibilidad")
    print("6. Salir")


def main():
    """Controla la ejecución del sistema."""
    inicializar_asientos()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            dia = obtener_dia()
            if dia is not None:
                mostrar_cartelera(dia)

        elif opcion == "2":
            dia, funcion = seleccionar_funcion()
            if funcion is not None:
                mostrar_asientos(dia, funcion)

        elif opcion == "3":
            reservar_asiento()

        elif opcion == "4":
            cancelar_reserva()

        elif opcion == "5":
            ver_disponibilidad()

        elif opcion == "6":
            print("\nGracias por utilizar CineMax. ¡Hasta pronto!")
            break

        else:
            print("Opción inválida. Seleccione una opción del 1 al 6.")


if __name__ == "__main__":
    main()
