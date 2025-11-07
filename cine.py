
precio_nino = 0
precio_joven= 5000
precio_adulto= 8000
precio_mayor= 4000

edad = int(input("ingrese su edad: "))
if edad<5:
    print("tu entrada es gratis!")

elif 5<=edad<=11: 
    print(f"El valor de tu entrada es de {precio_joven}$")

elif 12<=edad<=59:
    print(f"El valor de tu entrada es de {precio_adulto}$")

elif edad>=60:
    print(f"eres adulto mayor! Tenemos un descuento para ti, tu entrada cuesta {precio_mayor}$")
else:
    edad<0
    print("ERROR INGRESA UNA EDAD VALIDA")
    




