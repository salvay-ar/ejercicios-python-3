"""3. Contar palabras"""

def contarPalabras(f):
    listaDePalabras = f.split()
    cantidadDePalabras = len(listaDePalabras) 
    return cantidadDePalabras
    
    
frase = input("Ingrese una frase: ")
print(f"La frase '{frase}' tiene {contarPalabras(frase)} palabras")