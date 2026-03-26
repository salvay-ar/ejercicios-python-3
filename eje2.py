"""2. Definir función, parámetros, retorno,
capturar un valor o varios
"""

numero_a = float(input("Ingrese un número: "))
numero_b = float(input("Ingrese otro número: "))

def solicitar_nombre():
    nombre= input("Introduzca su nombre: ")
    return nombre
def multiplicar(a, b):
    return  a*b

 
print(f"Hola {solicitar_nombre()}")
res = print(f"{numero_a} x {numero_b} = {multiplicar(numero_a, numero_b):.2f}")