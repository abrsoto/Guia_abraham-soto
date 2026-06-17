nota = 0.0
salario = 0
salario_F = 0
salario_F = 973890
seguir = True
num_notas = 0
acumulador = 0.0
promedio = 0.0

num_notas = int(input("ingrese la cantidad de notas a promediar: "))


for i in range(num_notas):
    nota = float(input("Ingrese su nota a promediar(ejemplo:5.4): "))
    promedio = promedio + nota

acumulador = float(num_notas)
promedio = promedio / acumulador 
    
print(f"El promedio del usuario es de {promedio}")


if promedio > 6.0:
    print("Usuario califica para la beca")
elif promedio > 5.0:
    salario = int(input("Ingrese la renta total de su familia: "))
    if salario > salario_F:
       print("Usuario califica para la beca")
    else:
        print("Usuario no califica su promedio debe ser superior a 6.0 o superior a 5.0 y tener una renta familiar baja(973890 pesos) ")
else:
    print("Usuario no califica su promedio debe ser superior a 6.0 o superior a 5.0 y tener una renta familiar baja(973890 pesos) ")