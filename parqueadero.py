 

hora = int(input("¿cuantos horas ocupo el parqueadero rapidcar?: "))
if 0<= hora <=5:
    multiplicar = 2000*hora
    print(f"El valor de la tarifa es = {multiplicar}")

elif hora > 5:
    multiplicar1 = (2000*hora)+5000
    print(f"El valor de la tarifa es ={multiplicar1}")

else:
    hora <0 
    print("No se permiten numeros negativos")
