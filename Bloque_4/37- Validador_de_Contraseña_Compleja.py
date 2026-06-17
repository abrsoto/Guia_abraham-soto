contraseña = ""

contraseña = input("Ingresa tu contraseña: ")


if len(contraseña) > 8 and contraseña[0].isupper():
    print("Contraseña válida y segura.")
else:
    print("Contraseña rechazada. Debe tener mas de 8 caracteres y empezar con Mayúscula.")