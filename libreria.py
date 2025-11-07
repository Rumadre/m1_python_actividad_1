libro = 25000

e = input("Hola eres estudiante: s/n ")
if e == "s" or e == "si":
    print("al ser estudiante aplicas al 15% descuento")
    c= input("si tienes el cupon oficial digitalo: ")
    if c == "libro10":
     print("Gracias por redimir el cupon te aplica un 10% descuento adicional") 
     total = libro-(libro*0.25)
     print(f"(Valor total a pagar por el libro:{total}) ")
    elif c !="libro10":
       l = libro-(libro*0.15) 
       print(f"(El valor de tu libro es: {l})")
       
     
else:
   total = libro
   print("No aplicas para ningun descuento")
