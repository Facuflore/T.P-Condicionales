hemisferio = input("¿En qué hemisferio estás? (N/S): ").lower()
mes = input("¿Qué mes es?: ").lower()
dia = int(input("¿Qué día del mes es?: "))

if hemisferio == "n":
    if (mes == "diciembre" and dia >= 21) or mes in ("enero", "febrero") or (mes == "marzo" and dia < 21):
        print("Esta em Invierno")
    elif (mes == "marzo" and dia >= 21) or mes in ("abril", "mayo") or (mes == "junio" and dia < 21):
        print("Esta en Primavera")
    elif (mes == "junio" and dia >= 21) or mes in ("julio", "agosto") or (mes == "septiembre" and dia < 23):
        print("Esta en Verano")
    else:
        print("Esta em Otoño")

elif hemisferio == "s":
    if (mes == "junio" and dia >= 21) or mes in ("julio", "agosto") or (mes == "septiembre" and dia < 23):
        print("Esta en enInvierno")
    elif (mes == "septiembre" and dia >= 23) or mes in ("octubre", "noviembre") or (mes == "diciembre" and dia < 21):
        print("Esta en Primavera")
    elif (mes == "diciembre" and dia >= 21) or mes in ("enero", "febrero") or (mes == "marzo" and dia < 21):
        print("Esta en Verano")
    else:
        print("Esta en Otoño")

else:
    print("Hemisferio inválido")
