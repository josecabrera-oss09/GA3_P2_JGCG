# Jose Gabriel Cabrera Gómez

import pyfiglet

titulo = pyfiglet.figlet_format("Gabriel Cabrera")
print(titulo)


# Le solicitamos al usuario que ingrese una frase
frase = input("Introduce una frase: ")

# Le solicitamos al usuario que ingrese una letra
letra = input("Introduce una letra: ")

# Contador de cuantas veces se encuentra la letra en la frase
contador = 0

for i in frase:
    if i == letra:
        contador += 1
print("La letra '%s' aparece %2i veces en la frase '%s'." % (letra, contador, frase))