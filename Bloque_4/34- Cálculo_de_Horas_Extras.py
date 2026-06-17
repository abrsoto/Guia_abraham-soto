horas = 0
valor_hora = 0
sueldo = 0

horas = int(input("Ingrese la cantidad de horas trabajadas en la semana:  "))
valor_hora = int(input("Ingrese el valor de su hora laboral:  "))

if horas > 40:
    horas = horas - 40 
    horas = (valor_hora * 1.5) * horas
    sueldo = valor_hora * 40
    sueldo = horas + sueldo
else:
    sueldo = horas * valor_hora 

print(f"Su sueldo semanal con sus respectivas horas es de {sueldo}")