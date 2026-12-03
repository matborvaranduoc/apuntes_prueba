# --- FUNCIONES DE VALIDACIÓN ---

def validar_nombre(nombre):
    """Verifica que el nombre no esté vacío ni contenga solo espacios."""
    return len(nombre.strip()) > 0


def validar_edad(edad):
    """Verifica que la edad sea un número entero mayor que cero."""
    return isinstance(edad, int) and edad > 0


def validar_peso(peso):
    """Verifica que el peso sea un número decimal mayor que cero."""
    return isinstance(peso, float) and peso > 0


# --- FUNCIONES DEL MENÚ ---

def mostrar_menu():
    """Muestra las opciones del menú principal en pantalla."""
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Agregar mascota")
    print("2. Buscar mascota")
    print("3. Eliminar mascota")
    print("4. Actualizar estado")
    print("5. Mostrar mascotas")
    print("6. Salir")
    print("=====================================")


def leer_opcion():
    """Lee y valida la opción numérica elegida por el usuario sin while True."""
    opcion = 0
    opcion_valida = False

    while not opcion_valida:
        try:
            opcion = int(input("Seleccione una opción (1-6): "))
            if 1 <= opcion <= 6:
                opcion_valida = True
            else:
                print("Error: Debe ingresar un número entre 1 y 6.")
        except ValueError:
            print("Error: Entrada inválida. Por favor, ingrese un número entero.")

    return opcion


# --- FUNCIONES DE GESTIÓN DE MASCOTAS ---

def agregar_mascota(lista_mascotas):
    """Solicita datos, valida cada campo y agrega la mascota a la lista."""
    nombre = input("Ingrese el nombre de la mascota: ")
    if not validar_nombre(nombre):
        print("Error: El nombre no puede estar vacío ni ser solo espacios en blanco.")
        return

    try:
        edad = int(input("Ingrese la edad de la mascota (años): "))
    except ValueError:
        print("Error: La edad debe ser un número entero válido.")
        return

    if not validar_edad(edad):
        print("Error: La edad debe ser mayor que cero.")
        return

    try:
        peso = float(input("Ingrese el peso de la mascota (kg): "))
    except ValueError:
        print("Error: El peso debe ser un número decimal válido.")
        return

    if not validar_peso(peso):
        print("Error: El peso debe ser mayor que cero.")
        return

    mascota = {
        "nombre": nombre.strip(),
        "edad": edad,
        "peso": peso,
        "adoptado": False
    }
    lista_mascotas.append(mascota)
    print(f"Mascota '{mascota['nombre']}' registrada exitosamente.")


def buscar_mascota(lista_mascotas, nombre_buscar):
    """Busca una mascota por nombre exacto y retorna su índice o -1."""
    for i in range(len(lista_mascotas)):
        if lista_mascotas[i]["nombre"] == nombre_buscar:
            return i
    return -1


def actualizar_estado(lista_mascotas):
    """Actualiza el estado de adopción según el peso (<= 15.0 kg -> True)."""
    for mascota in lista_mascotas:
        if mascota["peso"] <= 15.0:
            mascota["adoptado"] = True
        else:
            mascota["adoptado"] = False


def mostrar_mascotas(lista_mascotas):
    """Actualiza estados y muestra todas las mascotas con el formato requerido."""
    actualizar_estado(lista_mascotas)
    print("\n=== LISTA DE MASCOTAS ===\n")

    if not lista_mascotas:
        print("No hay mascotas registradas en el sistema.")
        return

    for mascota in lista_mascotas:
        estado_texto = "ADOPTADO" if mascota["adoptado"] else "EN ADOPCION"
        print(f"Nombre: {mascota['nombre']}")
        print(f"Edad: {mascota['edad']}")
        print(f"Peso: {mascota['peso']}")
        print(f"Estado: {estado_texto}")
        print("********************************************")


# --- PROGRAMA PRINCIPAL ---

def main():
    mascotas = []
    opcion = 0

    while opcion != 6:
        mostrar_menu()
        opcion = leer_opcion()

        if opcion == 1:
            agregar_mascota(mascotas)

        elif opcion == 2:
            nombre = input("Ingrese el nombre de la mascota a buscar: ")
            posicion = buscar_mascota(mascotas, nombre)
            if posicion != -1:
                m = mascotas[posicion]
                estado = "ADOPTADO" if m["adoptado"] else "EN ADOPCION"
                print(f"\nMascota encontrada en la posición {posicion}:")
                print(f"Nombre: {m['nombre']} | Edad: {m['edad']} | Peso: {m['peso']} | Estado: {estado}")
            else:
                print(f"No se encontró ninguna mascota con el nombre '{nombre}'.")

        elif opcion == 3:
            nombre = input("Ingrese el nombre de la mascota a eliminar: ")
            posicion = buscar_mascota(mascotas, nombre)
            if posicion != -1:
                eliminada = mascotas.pop(posicion)
                print(f"La mascota '{eliminada['nombre']}' ha sido eliminada.")
            else:
                print(f"La mascota '{nombre}' no se encuentra registrada.")

        elif opcion == 4:
            actualizar_estado(mascotas)
            print("Estados de adopción actualizados correctamente.")

        elif opcion == 5:
            mostrar_mascotas(mascotas)

        elif opcion == 6:
            print("Gracias por usar el sistema. Vuelva Pronto.")


if __name__ == "__main__":
    main()