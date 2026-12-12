# Sistema de registro de mascotas
# Programacion Tradicional

# Funcion para registrar los datos de una mascota
def registrar_mascota():
    nombre = input("Ingrese el nombre de la mascota: ")
    especie = input("Ingrese la especie: ")
    edad = int(input("Ingrese la edad: "))

    return nombre, especie, edad


# Funcion para mostrar todas las mascotas registradas
def mostrar_informacion(mascotas):
    print("\n================================")
    print("     LISTA DE MASCOTAS")
    print("================================")

    for numero, mascota in enumerate(mascotas, start=1):
        nombre, especie, edad = mascota

        print("\nMascota numero:", numero)
        print("Nombre:", nombre)
        print("Especie:", especie)
        print("Edad:", edad, "años")


# Programa principal
print("================================")
print("      REGISTRO DE MASCOTAS")
print("================================")

# Lista para guardar los datos
mascotas = []

# Permitir registrar varias mascotas
while True:

    print("\nIngrese los datos de la mascota")

    mascota = registrar_mascota()

    # Guardar los datos registrados
    mascotas.append(mascota)

    # Preguntar si desea registrar otra mascota
    respuesta = input("\n¿Desea registrar otra mascota? (si/no): ")

    if respuesta.lower() != "si":
        break

# Mostrar todas las mascotas registradas
mostrar_informacion(mascotas)

print("\nRegistro finalizado correctamente.")
