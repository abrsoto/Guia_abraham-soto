base = 0
altura = 0
radio = 0
figu = ""

figu = input("Desea calcular el area de un (cuadrado), (triangulo) o un (circulo): ").lower()

match figu:
    case "cuadrado":
        base = int(input("Ingrese la base del cuadrado"))
        figu = base*base
        print (f"El area del cuadrado es de {figu}cm^2")
    case "triangulo":
        base = int(input("Ingrese la base del triangulo"))
        altura = int(input("Ingrese la altura del triangulo"))
        figu = (base*altura)/2
        print (f"El area del triangulo es de {figu}cm^2")
    case "circulo":
        radio = int(input("Ingrese el radio del circulo"))
        figu = (radio*radio)*3.14
        print (f"El area del circulo es de {figu}cm^2")

