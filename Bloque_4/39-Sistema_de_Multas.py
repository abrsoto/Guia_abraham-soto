velocidad = 0

velocidad = int(input("Velocidad detectada(km/h:  )"))

if velocidad > 140:
    print("Multa de $200 y retencion de licencia.")
elif velocidad > 120:
    print("Multa de $100.")
else:
    print("Velocidad dentro de los limites permitidos")