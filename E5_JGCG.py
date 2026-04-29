# Jose Gabriel Cabrera Gómez

# Solicitamos al usuario que ingrese una cantidad a invertir
inversion = float(input("¿Cantidad a invertir? "))

# Solicitamos al usuario que ingrese su interes anual
interes = float(input("¿Interés porcentual anual? "))

# Solicitamos al usuario que ingrese su edad
años = int(input("¿Años?"))


for i in range(años):
    inversion *= 1 + interes / 100 
    print("Capital tras " + str(i+1) + " años: " + str(round(inversion, 2)))