#if <, else (si y no)
edad: int=int(input("Ingrese su edad: "))
if edad>=18 and edad<70:
    print("Es mayor de edad")
elif edad<18 and edad >1:
    print("Es menor de edad")
else:
    print("Entrada invalida")