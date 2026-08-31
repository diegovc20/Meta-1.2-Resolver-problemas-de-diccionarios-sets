# Nombre de Alumno: Diego Valle Cuevas
# Grupo: 952
# Fecha: 29-08-2026
# Problema: Gestiona un inventario de productos en una tienda utilizando diccionarios. Las claves pueden ser los códigos de producto y los valores pueden ser diccionarios con información como el nombre, precio y cantidad en stock. Debe tener funciones para agregar, editar, eliminar producto, además de funciones para realizar venta e imprimir inventario.



# Primero creamos el diccionario de cada producto dentro del diccionario principal
inventario = {
    "PDCT01": {
        "nombre": "Laptop",
        "precio": 12000,
        "cantidad": 5
    },
    "PDCT02": {
        "nombre": "Mouse",
        "precio": 350,
        "cantidad": 10
    },
    "PDCT03": {
        "nombre": "Keyboard",
        "precio": 670,
        "cantidad": 4
    },
    "PDCT04": {
        "nombre": "Camera",
        "precio": 1800,
        "cantidad": 21
    },
    "PDCT05": {
        "nombre": "Pencil",
        "precio": 600,
        "cantidad": 2
    }
}


# Definimos la funcion para crear nuevos productos y su inventario
def agregar_producto(codigo, nombre, precio, cantidad):
    if codigo not in inventario:
        inventario[codigo] = {
            "nombre": nombre,
            "precio": precio,
            "cantidad": cantidad
        }
        print("Producto agregado correctamente")
    else:
        print("El producto ya existe")

# Probamos agregando un ipad
print("======================================================================")
agregar_producto("PDCT06", "Ipad", 10000, 8)
print(inventario)

# Definos otra funcion para editar los ya existentes.
def editar_producto(codigo, nombre, precio, cantidad):
    if codigo in inventario:
        inventario[codigo]["nombre"] = nombre
        inventario[codigo]["precio"] = precio
        inventario[codigo]["cantidad"] = cantidad
        print("Producto editado correctamente")
    else:
        print("El producto no existe")

# Probamos editando el mouse
print("======================================================================")
editar_producto("PDCT02", "Mouse Gamer", 500, 8)
print(inventario)



# Definimos la funcion para borrar productos
def eliminar_producto(codigo):
    if codigo in inventario:
        inventario.pop(codigo)
        print("Producto eliminado correctamente")
    else:
        print("El producto no existe")

# Probamos eliminando el 1
print("======================================================================")
eliminar_producto("PDCT01")
print(inventario)



# Definimos la función para realizar ventas
def realizar_venta(codigo, cantidad):
    if codigo in inventario:
        if inventario[codigo]["cantidad"] >= cantidad:
            inventario[codigo]["cantidad"] = inventario[codigo]["cantidad"] - cantidad
            print("Venta realizada correctamente")
        else:
            print("No hay suficiente cantidad en inventario")
    else:
        print("El producto no existe")




# Definimos la función para imprimir todo el inventario disponible
def imprimir_inventario():
    for codigo, producto in inventario.items():
        print("Código:", codigo)
        print("Nombre:", producto["nombre"])
        print("Precio:", producto["precio"])
        print("Cantidad:", producto["cantidad"])
        print("-----------------------------")


#Probamos estas ultimas 2 funciones
print("======================================================================")
if __name__ == "__main__":
    realizar_venta("PDCT02", 2)
    imprimir_inventario()
