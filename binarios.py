print("Digita el numero de la opcion de interes")
print("1. Decimal a binario")
print("2. Binario a decimal")

opcion = int(input("Elige una opcion: "))

if opcion == 1:
    decimal = int(input("Ingresa un numero decimal: "))
    binario = bin(decimal)[2:]
    print("Binario:", binario)

elif opcion == 2:
    binario = input("Ingresa un numero binario: ")
    decimal = int(binario, 2)
    print("Decimal:", decimal)

else:
    print("Opcion no valida")