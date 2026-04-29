# Jose Gabriel Cabrera Gómez

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")
print(titulo)

# Le solicitamos al usuario que ingrese un numero
palabra = input("Introduce una palabra: ")

for i in range(len(palabra)-1, -1, -1):
    print(palabra[i])