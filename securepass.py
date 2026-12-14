import random
import string

historial = []

def evaluar_seguridad(password):

    puntos = 0

    if len(password) >= 8:
        puntos += 1

    if any(c.isupper() for c in password):
        puntos += 1

    if any(c.islower() for c in password):
        puntos += 1

    if any(c.isdigit() for c in password):
        puntos += 1

    if any(c in "!@#$%&*?" for c in password):
        puntos += 1

    if puntos <= 2:
        return "BAJA"
    elif puntos <= 4:
        return "MEDIA"
    else:
        return "ALTA"


def generar_password():

    try:

        longitud = int(input("Ingrese longitud: "))

        if longitud < 4:
            print("La longitud mínima es 4")
            return

        mayusculas = input("¿Incluir mayúsculas? (s/n): ")
        numeros = input("¿Incluir números? (s/n): ")
        simbolos = input("¿Incluir símbolos? (s/n): ")

        caracteres = string.ascii_lowercase

        if mayusculas.lower() == "s":
            caracteres += string.ascii_uppercase

        if numeros.lower() == "s":
            caracteres += string.digits

        if simbolos.lower() == "s":
            caracteres += "!@#$%&*?"

        password = ""

        for i in range(longitud):
            password += random.choice(caracteres)

        historial.append(password)

        print("\nContraseña generada:")
        print(password)

        print("Seguridad:",
              evaluar_seguridad(password))

    except ValueError:
        print("Ingrese solamente números")


def ver_historial():

    if len(historial) == 0:
        print("No existen contraseñas")

    else:

        print("\nHistorial")

        for i, p in enumerate(historial, start=1):
            print(i, "-", p)


def guardar_historial():

    archivo = open("historial.txt", "w")

    for p in historial:
        archivo.write(p + "\n")

    archivo.close()

    print("Historial guardado")


def estadisticas():

    fuertes = 0

    for p in historial:

        if evaluar_seguridad(p) == "ALTA":
            fuertes += 1

    print("\n=== Estadísticas ===")
    print("Total:", len(historial))
    print("Fuertes:", fuertes)


while True:

    print("\n=================")
    print("SECUREPASS AI")
    print("=================")
    print("1. Generar contraseña")
    print("2. Ver historial")
    print("3. Guardar historial")
    print("4. Estadísticas")
    print("5. Salir")

    opcion = input("Seleccione: ")

    if opcion == "1":
        generar_password()

    elif opcion == "2":
        ver_historial()

    elif opcion == "3":
        guardar_historial()

    elif opcion == "4":
        estadisticas()

    elif opcion == "5":
        print("Programa finalizado")
        break

    else:
        print("Opción inválida")
