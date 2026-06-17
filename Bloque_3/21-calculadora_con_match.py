num1 = 0
num2 = 0
resultado = 0
calculo = ""

num1 = int(input("Ingrese primer numero"))
num2 = int(input("Ingrese segundo numero"))

calculo = input("Ingrese simbolo(+,-,*,/)")

match calculo:
    case "+":
        resultado = num1 + num2 
        print (f"El resultado de la suma da {resultado}")
    case "-":
        resultado = num1 - num2 
        print (f"El resultado de la resta da {resultado}")   
    case "*":
        resultado = num1 * num2
        print (f"El resultado de la multipicacion da {resultado}")
    case "/":
        resultado = num1 / num2
        print (f"El resultado de la division da {resultado}")
        