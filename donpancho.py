pan = 300 
c = 0.10
d = 0.20

a = int(input("ingrese la cantidad de panes comprados: "))
if (20<= a <=50):
    print("TIENES UN 10% DE DESCUENTO EN TU COMPRA")
    operacion_combinada = a*pan-((a*pan)*c)
    print(f"CON DESCUENTO TU COMPRA QUEDA EN: {operacion_combinada}")
elif 1 <= a <= 19:
    operacion_sin = a*pan
    print("NO APLICAS PARA DESCUENTO EN TU COMPRA")
    print(f"EL VALOR DE TU COMPRA ES: {operacion_sin}" )

elif a>50:
    print("TIENES UN 20% DE DESCUENTO EN TU COMPRA")
    operacion__combinada = a*pan-((a*pan)*d)
    print(f"Con descuento tu compra queda en:{operacion__combinada}")
else:
    a<0
    print("!ERROR!Cantidad invalida El numero ingresado debe ser mayor a CERO")

    