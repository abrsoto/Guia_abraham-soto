tem = 0
conversor = ""

conversor = input("Desea convertir Celcius(opcion: C) o Fahrenheit(opcion: F):  ").strip().upper()

match conversor:
    case "C":
        tem = int(input("Ingrese la temperatura en Celcius"))
        tem = (tem * 1.8) + 32
        print(f"La temperatura en Fahrenheit es de {tem}°F")
    case "F":
        tem = int(input("Ingrese la temperatura en Fahrenheit"))
        tem = (tem - 32) / 1.8
        print(f"La temperatura en Celcius es de {tem}°C")
