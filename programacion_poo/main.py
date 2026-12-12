from mascota import Mascota

# ===== PRIMERA MASCOTA =====
print("Ingrese los datos de la primera mascota")
nombre1 = input("Nombre: ")
especie1 = input("Especie: ")
edad1 = int(input("Edad: "))

mascota1 = Mascota(nombre1, especie1, edad1)

print("\n===== PRIMERA MASCOTA =====")
mascota1.mostrar_informacion()
mascota1.hacer_sonido()

# ===== SEGUNDA MASCOTA =====
print("\nIngrese los datos de la segunda mascota")
nombre2 = input("Nombre: ")
especie2 = input("Especie: ")
edad2 = int(input("Edad: "))

mascota2 = Mascota(nombre2, especie2, edad2)

print("\n===== SEGUNDA MASCOTA =====")
mascota2.mostrar_informacion()
mascota2.hacer_sonido()
