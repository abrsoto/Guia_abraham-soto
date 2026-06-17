num = ""
suma = 0
num = input("Ingrese un numero de 3 digitos:  ")


if len(num) == 3 and num.isdigit():
    suma = int(num[0]) + int(num[1]) + int(num[2])
    print(f"La suma de los dígitos es: {suma}")
else:
    print("Por favor, ingresa exactamente un numero de tres digitos.")