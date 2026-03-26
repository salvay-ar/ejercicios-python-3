"""1. Define una lista de diccionarios que 
represente información personal.
nombre,edad. Luego, accede a
elementos específicos de la lista, 
como el primer diccionario, el nombre 
de la primera persona y la edad de la 
segunda persona, para finalmente imprimir
los resultados en la consola.
"""
personas = [
    {"nombre":"Ariana", "edad":17, "cumpleaños":"06.01"},
    {"nombre":"Ender", "edad":2, "cumpleaños":"17.12"},
    {"nombre":"Gael", "edad":21, "cumpleaños":"05.06"}
]

print(f"El primer diccionario es {personas[0]}")


print(f" El nombre de la primera persona es: {personas[0]["nombre"]}")
print(f" La edad de la segunda persona es: {personas[1]["edad"]}")


##1.2. Del punto 1, recorrer y mostrar k,v
for persona in personas:
  for key, valor in persona.items():
      print(f"{key}: {valor}")