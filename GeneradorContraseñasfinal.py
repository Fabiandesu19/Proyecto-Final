
TIPOS = (
    ("mayúsculas", "ABCDEFGHJKLMNPQRSTUVWXYZ"),
    ("minúsculas", "abcdefghijkmnpqrstuvwxyz"),
    ("números", "23456789"),
    ("símbolos", "!@#$%&*?-_+="),
)
def pedir_longitud():
    while True:
        texto = input("Longitud (8 a 32): ")
        # Operadores lógicos y relacionales
        if texto.isdecimal() and 8 <= int(texto) <= 32:
            return int(texto)
        print("Valor no válido.")

def elegir_tipos():
    while True:
        elegidos = []
        for nombre, caracteres in TIPOS:
            respuesta = input("¿Usar " + nombre + "? (s/n): ")
            if respuesta == "s" or respuesta == "S":
                elegidos.append(caracteres)
        if len(elegidos) >= 2:
            return elegidos
        print("Elige al menos dos tipos.")

def generar(longitud, grupos, semilla):
    alfabeto = "".join(grupos)
    while True:
        clave = ""
        for i in range(longitud):
            semilla = (semilla * 48271) % 2147483647
            clave = clave + alfabeto[semilla % len(alfabeto)]
        completa = True
        for grupo in grupos:
            presente = False
            for c in clave:
                if c in grupo:
                    presente = True
            if not presente:
                completa = False
        if completa:
            return clave, semilla 

def evaluar(longitud, cantidad):
    if longitud >= 14 and cantidad >= 3:
        return "Fuerte"
    elif longitud >= 10 and cantidad >= 3:
        return "Media"
    return "Débil"

def main():
    semilla = 1
    historial = [] 
    opcion = ""
    while opcion != "3":
        print("\n1. Generar  2. Ver resumen  3. Salir")
        opcion = input("Opción: ")
        if opcion == "1":
            longitud = pedir_longitud()
            grupos = elegir_tipos()
            frase = input("Escribe letras al azar: ")
            semilla = semilla + id(object())
            for c in frase:
                semilla = (semilla * 131 + ord(c)) % 2147483647
            if semilla % 2147483647 == 0:
                semilla = 1
            clave, semilla = generar(longitud, grupos, semilla)
            registro = {  # DICCIONARIO
                "longitud": longitud,
                "fortaleza": evaluar(longitud, len(grupos)),
            }
            historial.append(registro)
            print("Contraseña:", clave)
            print("Fortaleza:", registro["fortaleza"])
        elif opcion == "2":
            if len(historial) == 0:
                print("Aún no hay contraseñas.")
            for numero, dato in enumerate(historial, 1):
                print(numero, "- longitud", dato["longitud"], "-", dato["fortaleza"])
        elif opcion != "3":
            print("Opción no válida.")
    print("¡Hasta luego!")


main()