civil = ""

civil = input("ingrese la letra a su convenienca(S,C,V,D)").strip().upper()

match civil:
    case "S":
        print("soltero")
    case "C":
        print("Casado")
    case "V":
        print("Viudo")
    case "D":
        print("Divorciado")