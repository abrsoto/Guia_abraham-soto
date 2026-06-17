correo = ""


correo = input("Ingrese su correo: ").strip().lower()

if "@" in correo and "." in correo:
    print("El correo parece válido.")
else:
    print("Correo inválido: falta el @ o el punto.")

