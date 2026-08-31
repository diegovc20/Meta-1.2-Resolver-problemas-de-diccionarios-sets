
# Nombre de Alumno: Diego Valle Cuevas
# Grupo: 952
# Fecha: 29-08-2026
# Problema:  Tú y tu mejor amigo están creando un sistema secreto para enviar mensajes entre ustedes sin que nadie más pueda entenderlos. Deciden utilizar un método de encriptación y desencriptación basado en listas o diccionarios.

# Parte 1 Encriptación

diccionario_encriptacion = {
    "a": "A1#",
    "b": "B2$",
    "c": "C3%",
    "d": "D4&",
    "e": "E5@",
    "f": "F6!",
    "g": "G7#",
    "h": "H8$",
    "i": "I9%",
    "j": "J1&",
    "k": "K2@",
    "l": "L3!",
    "m": "M4#",
    "n": "N5$",
    "o": "O6%",
    "p": "P7&",
    "q": "Q8@",
    "r": "R9!",
    "s": "S1#",
    "t": "T2$",
    "u": "U3%",
    "v": "V4&",
    "w": "W5@",
    "x": "X6!",
    "y": "Y7#",
    "z": "Z8$",
    " ": "___"
}

def encriptar_mensaje(mensaje):
    mensaje_encriptado = ""

    for letra in mensaje:
        if letra in diccionario_encriptacion:
            mensaje_encriptado = mensaje_encriptado + diccionario_encriptacion[letra]

    return mensaje_encriptado

if __name__ == "__main__":
    print(encriptar_mensaje("tarea terminada"))


# Parte 2 Desencriptación

# Invertimos los valores y su "encriptación"
diccionario_desencriptacion = {}

for clave, valor in diccionario_encriptacion.items():
    diccionario_desencriptacion[valor] = clave


def desencriptar_mensaje(mensaje):
    mensaje_desencriptado = ""

    for i in range(0, len(mensaje), 3):
        codigo = mensaje[i:i+3]

        if codigo in diccionario_desencriptacion:
            mensaje_desencriptado = mensaje_desencriptado + diccionario_desencriptacion[codigo]

    return mensaje_desencriptado


if __name__ == "__main__":
    print(desencriptar_mensaje("O6%K2@"))