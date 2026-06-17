
num1 = 0
num2 = 0
num3 = 0

num1 = int(input("Ingrese primer numero"))
num2 = int(input("Ingrese segundo numero"))
num3 = int(input("Ingrese tercero numero"))

if num1 > num2 and num1 > num3:
    print(f"El primer numero es el mayor ({num1})")
if num2 > num1 and num2 > num3:
    print(f"El segundo numero es el mayor ({num2})")
if num3 > num1 and num3 > num2:
    print(f"El tercer numero es mayor ({num3})")