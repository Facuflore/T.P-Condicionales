contra=input("Ingrese una contraseña de entre 8 y 14 caracteres: ")
caract=len(contra)

if caract>=8 and caract<=14:
    print("Ha ingresado una contraseña correcta")
else:
    print("Por favor, ingrese una contraseña de entre 8 y 14 caracteres")