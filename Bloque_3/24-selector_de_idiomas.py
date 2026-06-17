idioma = ""

idioma = input("Ingrese su idioma (ES,EN,FR)").strip().upper()

match idioma:
    case "ES":
        print("Hola compañeros")
    case "EN":
        print("Hello colleagues")
    case "FR":
        print("Bonjour à tous")