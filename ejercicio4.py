edad=int(input("Ingrese su edad "))
if edad<12:
    print("Permanece a la categoria de: Niño/a")
elif edad>=12 and edad<18:
    print("Pertence a la categoria de adolescente")
elif edad>=18 and edad<30:
    print("Pertenece a la categoria de Adulto/a joven")
else:
    print("Pertenece a la categoria Adulto/a")