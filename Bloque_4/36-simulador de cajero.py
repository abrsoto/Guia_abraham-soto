saldo = 0
opcion = 1
retiro = 0
deposito = 0
seguir = True

saldo = 500000  




while seguir:
    print("1. Consultar | 2. Depositar | 3. Retirar | 4. Salir")
    opcion = input("Elige una opción: ")

    match opcion:
      case "1":
       print(f"Tu saldo actual es: ${saldo}")
      case "2":
       deposito = int(input("Monto a depositar: "))
       saldo = deposito + saldo
       print(f"Depósito exitoso. Nuevo saldo: ${saldo}")
      case "3":
       retiro = int(input("Monto a retirar: "))
       if retiro <= saldo:
          saldo = saldo - retiro
          print(f"Retiro exitoso. Saldo restante: ${saldo}")
       else:
          print("Saldo insuficiente.")
      case "4":
        print("Usuario finalizado")
        seguir = False
