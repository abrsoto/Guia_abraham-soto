

año = 0

año = int(input("Ingrese el año que desea calcular: "))

if año % 4:
    if año % 100:
        print(f"El {año} no es un año bisiesto")
