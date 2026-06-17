
nom1 = "" 
nom2 = ""
nom1_cant = 0
nom2_cant = 0

nom1 = input("Ingresa primer nombre").strip()
nom2 = input("Ingresa segundo numero").strip()

nom1_cant = len(nom1)
nom2_cant = len(nom2)

if nom1_cant > nom2_cant:
    print(f"{nom1} es el nombre mas largo")
elif nom1_cant == nom2_cant :
    print (f"{nom1} y {nom2} tienen la misma cantidad de caractertes")
else:
    print(f"{nom2} es el nombre mas largo")      