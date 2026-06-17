
lado1 = 0
lado2 = 0
lado3 = 0

num1 = int(input("Ingrese primer lado: "))
num2 = int(input("Ingrese segundo lado: "))
num3 = int(input("Ingrese tercer lado: "))

if num1 == num2 and num1 == num3 and num2 == num3:
    print("Los lados corresponden a un triangulo equilatero")
elif num1 == num2 or num1 == num3 or num2 == num3:
    print("Los lados corresponden a un triangulo isosceles")
else:
    print("Ninguno de los lados son iguales corresponde a un triangulo escaleno")