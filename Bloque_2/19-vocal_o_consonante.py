vocales = ""
letra = ""

letra = input("Ingresa letra").lower().strip()

vocales = "aeiou"

if letra in vocales:
    print("La letra ingresada es una vocal")
else:
    print("La letra ingresada es una consonante")   