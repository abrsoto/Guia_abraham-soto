
tem = 0
n = 0
tem = int(input("Ingresa la temperatura actual en Celcius: "))

match tem:
    case n if n < 15:
        print(f"En la temperatura de {tem}°C hace frio")
    case n if  15 <= n <= 24 :
        print(f"En la temperatura de {tem}°C esta templado")
    case n if n > 24 :
        print(f"En la temperatura de {tem}°C hace calor")