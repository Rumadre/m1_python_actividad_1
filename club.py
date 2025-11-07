edad = int(input("ingrese edad: "))
if edad >=18: 
    d = input("Muestrame documento lo tienes: s/n: ")
    if d == "s" or d == "si":
        print("Puedes ingresar")
    elif d == "n" or d == "no":
        print("Debes presentar documento para ingresar")    

elif edad <18:
    print("Entrada denegada")  

           