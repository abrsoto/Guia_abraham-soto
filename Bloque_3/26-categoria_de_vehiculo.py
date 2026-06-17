ruedas = 0

ruedas = input("Cuantas ruedas tiene su vehiculo(2,4,6,10)")

match ruedas:
    case "2":
        print ("Su vehiculo puede ser una motocicleta, Bicicleta o Patinete eléctrico")
    case "4":
        print ("Su vehiculo puede ser un Automóvil, Camioneta o Cuatrimoto")
    case "6":
        print ("Su vehiculo puede ser un Camión rígido, Autobús de tres ejes o Camioneta")
    case "10":
        print ("Su vehiculo puede ser un Tractocamión de 3 ejes o Camión de volteo")