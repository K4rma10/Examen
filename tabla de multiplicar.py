# Tabla de multiplicar. 

def pedir_datos():
    numero = int(input("Dame un número: "))
    limite = int(input("Hasta qué número quieres la tabla?: "))
    return numero, limite

def tabla_multiplicar():
    num, tope = pedir_datos()

    contador = 1
    while contador <= tope:
        print(f"{num} x {contador} = {num * contador}")
        contador += 1

tabla_multiplicar()
