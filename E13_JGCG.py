# Jose Gabriel Cabrera Gómez

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")
print(titulo)

while True:
    # Le solicitamos al usuario que ingrese lo que quiera
    frase = input("Introduce algo: ")
    
    # Utilizamos un if para verificar la palabra salir y que 
    # se rompa el bucle
    if frase == "salir":
        break
    print(frase)