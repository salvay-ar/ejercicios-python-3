"""4. Verificación de Palíndromos"""

def verificarPalindromo(p):
    palindromo= list(p.lower().replace(" ", ""))
    inversaPalindromo = []

    es = "es"
    for letra in palindromo:
      inversaPalindromo.insert(0, letra)
    
    for i in range(len(palindromo)):
        letraOrig = palindromo[i]
        letraInv = inversaPalindromo[i]
        
        if letraOrig != letraInv:
            es = "no es"
            break 
    return es

entrada = input("Ingresá tu frase / palabra acá: ")
print(f"´{entrada}´ {verificarPalindromo(entrada)} un palindromo")
      