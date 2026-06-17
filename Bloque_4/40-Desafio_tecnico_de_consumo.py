num = 0.0


num = float(input("Ingrese valor de consumo/inyección: "))

if num < 0:
    if num < -100:
        print("Inyección excedente.")
    else:
        print("Inyección dentro de parámetros.")
else:
    if num <= 100:
        costo = num * 10
    elif num <= 200:
        costo = (100 * 10) + ((num - 100) * 15)
    else:
        costo = (100 * 10) + (100 * 15) + ((num - 200) * 20)
    
    print(f"El costo total es: ${costo}")