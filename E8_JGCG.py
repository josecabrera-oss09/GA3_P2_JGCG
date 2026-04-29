# Jose Gabriel Cabrear Gómez

# Solicitamos al usuario que ingrese la altura del triangulo
altura = int(input("Ingrese la altura del triangulo: "))

for i in range(1, altura + 1, 2):
    for j in range(i, 0, -2):
        print(j, end=" ")
    print("")