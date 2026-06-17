
producto = 0
valor_producto = 4990

print("Si lleva sobre 10 productos recibe un 15% de descuento")
print("")
producto = int(input("Ingrese la cantidad de productos que lleva"))

if producto >= 10 :
    valor_producto = valor_producto*producto
    valor_producto = valor_producto* 0.85
    print (f"El total de su boleta es de {valor_producto}")
else:
    valor_producto = valor_producto*producto
    print (f"El total de su boleta es de {valor_producto}")