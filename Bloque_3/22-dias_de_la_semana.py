
dia = 0


dia = input("Ingrese un numero del 1 al 7 para indicar que dia de la semana es").strip()

match dia:
    case "1":
        print("El numero ingresado es dia Lunes")
    case "2":
        print("El numero ingresado es dia martes")
    case "3":
        print("El numero ingresado es dia miercoles")
    case "4":
        print("El numero ingresado es dia jueves")
    case "5":
        print("El numero ingresado es dia viernes")
    case "6":
        print("El numero ingresado es dia sabado")
    case "7":
        print("El numero ingresado es dia domingo")