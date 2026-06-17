año = 0

año = int(input("Ingrese el año que desea calcular: "))

if año % 4 == 0:
    if año % 100 == 0:
        if año % 400 == 0:
            print(f"El {año} si es un año bisiesto")
        else:
           print(f"El {año} no es un año bisiesto")
    else:
       print(f"El {año} si es un año bisiesto")
else:
 print(f"El {año} no es un año bisiesto")