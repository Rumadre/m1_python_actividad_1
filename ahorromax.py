producto = 2000
envio = 5000
d1 = 0.05
d2 = 0.15


u =int(input("Ingrese valor de las unidades a compra: "))
if 10<= u <= 29:
    descuento = (producto*d1)+ (producto * u) 
    total=descuento
    print(f"(Total es: {descuento} )")
    

elif u >= 30: 
    descuento = (producto*d2)+ (producto * u) 
    total = descuento
    print(f"(Total es: {descuento})")



if descuento < 50000:
    print(f"con envio:{total+5000} ")



      
  
 

    
