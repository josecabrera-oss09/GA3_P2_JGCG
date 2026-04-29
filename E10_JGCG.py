# Jose Gabriel Cabrera Gómez

# Le solicitamos al usuario que ingrese un numero entero
numero = int(input("Introduce un número entero: "))

i = 2

# Iniciamos el bucle para verificar si el numero es par o impar
while numero % i != 0:
    i += 1
if i == numero:
    print(str(numero) + " es primo")
else:
    print(str(numero) + " no es primo")