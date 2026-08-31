
# Nombre de Alumno: Diego Valle Cuevas
# Grupo: 952
# Fecha: 29-08-2026
# Problema: Desarrolla un sistema de reservas utilizando sets. Crea conjuntos para representar habitaciones disponibles y habitaciones reservadas en un hotel. Permite a los usuarios realizar reservas, liberar habitaciones y mostrar la disponibilidad actual. NOTA: No utilizar menú,  solo las funciones , realizar las pruebas necesarias para verificar funcionamiento adecuado.


# Declaramos funciones en sets para que no haya datos repetidos
habitaciones_ocupadas = set()
habitaciones_disponibles = {101,102,103,104,105,106,107,108,109,110}


# Definimos la funcion para reservar habitaciones, verificando que esta la habitacion dentro del set de habitaciones disponibles y la elimina, y la añade a la lista de habitaciones ocupadas.
def reservar_habitacion(habitacion):
    if habitacion in habitaciones_disponibles:
        habitaciones_disponibles.remove(habitacion)
        habitaciones_ocupadas.add(habitacion)
        print("Se reservó correctamente")
    else:
        print("Habitación no disponible")



# Definimos la funcion para liberarlas, verificando que esta en la lista de ocupadas, la borra y añade a la lista de disponible.
def liberar_habitacion(habitacion):
    if habitacion in habitaciones_ocupadas:
        habitaciones_ocupadas.remove(habitacion)
        habitaciones_disponibles.add(habitacion)
        print("Habitación liberada")



# Definimos la funcion para mostrar las habitaciones disponibles.
def mostrar_disponibilidad():
    print(f"Habitaciones disponibles:{habitaciones_disponibles}")



if __name__ == "__main__":
    reservar_habitacion(105)
    reservar_habitacion(105)
    liberar_habitacion(105)
    mostrar_disponibilidad()