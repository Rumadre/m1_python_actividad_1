tecnica = 0.7
logica= 0.3


nota = int(input("ingresa tu nota tecnica: "))
if nota >=3:
    print("aprobado")
elif 2<=nota <3:
    print("Revision")   
else:
    print("Reprobado")

nota2 =int(input("ingrese su nota logica: "))
if nota2 >=3:
    print("aprobado")
elif 2<=nota2 <3:
    print("Revision")   
else:
    print("Reprobado")
nota_final = (nota*0.7)+(nota2*0.3)
print(f"SU NOTA FINAL ES {nota_final}")
if nota_final >=3:
    print("aprobado")
elif 2<=nota_final <3:
    print("Revision")   
else:
    print("Reprobado")



