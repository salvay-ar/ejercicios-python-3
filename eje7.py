"""7. Integrador: Crear programa que permita
al usuario agregar tareas con descripción, 
fecha límite y prioridad, así como mostrar 
la lista de tareas. 
Este menú se repite hasta que el usuario elige salir."
"""

print("Bienvenid@ a tu lista de tareas ¿Qué te gustaría hacer?")

tareas = []
def agregarTarea ():
    
    tarea = {}
    descripcion = input("Descripción: ")  
    fechaLimite = input("Fecha Límite: ") 
    Prioridad = input("Prioridad (Alta, Media, Baja): ") 
    while Prioridad.lower() not in ["alta", "media", "baja"]:
        print("Error: Elija una prioridad válida.")
        Prioridad = input("Prioridad (Alta, Media, Baja): ") 
             
    tarea["Descripción"] = descripcion
    tarea["Fecha Límite"] = fechaLimite
    tarea["Prioridad"] = Prioridad
    
    tareas.append(tarea)
    print("Tarea agregada")
    
while True:
    operacion = input("Mostrar mi lista (1), Ingresar nueva tarea (2) Salir (3):...")
    
    if operacion == "1":
        num = 0
        for tarea in tareas:
            num+= 1
            print(F"Tarea {num} ")
            for key, valor in tarea.items():
             print(f"{key}: {valor}")
        
    elif operacion == "2":
        agregarTarea()
    elif operacion == "3":
        print("Nos vemos :)")
        break
    else:
        print("Operación invalida")