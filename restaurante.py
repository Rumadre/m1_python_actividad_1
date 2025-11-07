menu = 12000
bebida = 3000
iva = 0.08

print("¿EL menu puede venir con bedida deseas?:s/n")
a=input("").lower()
if a == "s" or a == "si":
    operacion = (menu+bebida)*iva + (menu+bebida)
    print(f"El valor de tu almuerzo con IVA incluido es de {operacion} ") 

elif a == "n" or a == "no":
    operacion1= (menu*iva) + menu
    print(f"El valor de tu almuerzo con IVA incluido es de {operacion1}")   


 

