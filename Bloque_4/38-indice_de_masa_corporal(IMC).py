peso = 0.0
altura = 0.0
imc = 0.0


peso = float(input("Peso (kg): "))
altura = float(input("Altura (cm): "))

altura = altura / 100
imc = peso / (altura * altura)
print(f"Tu IMC es de: {imc:.1f}")

if imc < 18.5:
    print("Clasificación: Bajo peso")
elif 18.5 <= imc < 25:
    print("Clasificación: Normal")
elif 25 <= imc < 30:
    print("Clasificación: Sobrepeso")
else:
    print("Clasificación: Obesidad")