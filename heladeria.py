chocolate = 4000
vainilla = 3500
topping = 1000
precio_sabor = 0

print("escoja el sabor de helado entre: \n1. chocolate \n2. vainilla ")
sabor = input("").lower()

if sabor == "1" or sabor == "chocolate":
    
    print("¿Deseas agregar topping a tu helado?:s/n ")
    eleccion=input("").lower()
    if eleccion == "s":
        print(f"tu valor {topping+chocolate}")
    elif  eleccion=="n":
        print(f"tu valor {chocolate}")

elif sabor == "2" or sabor == "vainilla":

    print("¿deseas agregar topping a tu helado?:s/n ")
    eleccion=input("").lower()
    if eleccion == "s":
        print(f"tu valor {topping+chocolate}")
    elif eleccion=="n":
        print(f"tu valor {vainilla}")    

else:
    print("SABOR NO DISPONIBLE")
    
    







