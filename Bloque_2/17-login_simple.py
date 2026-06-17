
usuario = ""
contraseña = " "
usuario_guardado = ""
contraseña_guardada = ""

usuario = input("Ingresar nombre se usuario para registrar").strip()
contraseña = input("Ingresar nombre se contraseña").strip()
usuario_guardado = usuario
contraseña_guardada = contraseña

print("Usuario Registrado")

print ("Ingrese usuario y contraseña para ingresar")
print ("")
usuario = input("Ingresar nombre se usuario").strip()
contraseña = input("Ingresar nombre se contraseña").strip()

if usuario == usuario_guardado and contraseña == contraseña_guardada:
    print ("Usuario ingresado con exito")
else :
    print ("Usuario y controseña no coinciden con nuestra base de datos reintente")
    

