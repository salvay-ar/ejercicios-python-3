"""6. map() con lambda"""

numeros = [1, 6, 9, 3, 112]
al_cuadrado = list(map(lambda x: x**2, numeros))

print(al_cuadrado)  

nombres = ["ARI", "ENDER", "GAEL"]
mayusculas = list(map(lambda nombre: nombre.lower(), nombres))

print(mayusculas)