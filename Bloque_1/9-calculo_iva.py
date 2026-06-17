neto = 0
total = 0

neto = int(input("Ingrese el valor neto de su producto: "))
total = neto * 0.19 
print (f"El IVA es de {total} pesos")
total = total + neto
print (f"El precio de su producto es de {total} pesos en precio bruto")