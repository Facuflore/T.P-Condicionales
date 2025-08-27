nombre=input("Ingrese su nombre ")
print("Diferentes formas de poner tu nombre")
print("1-Si quiere su nombre en mayúsculas. Por ejemplo: PEDRO.")
print("2-Si quiere su nombre en minúsculas. Por ejemplo: pedro.")
print("3- Si quiere su nombre con la primera letra mayúscula. Por ejemplo: Pedro.")
numero=int(input("De que manera quiere que pongamos su nombre"))
if numero==1:
    print(nombre.upper())
elif numero==2:
    print(nombre.lower())
elif numero==3:
    print(nombre.title())
print(f"Quedaria como: {nombre}")