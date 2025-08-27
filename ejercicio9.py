magn=float(input("Ingrese la magnitud del terremoto "))
if magn<3 and magn>=0:
    print("muy leve (imperceptible).")
elif magn>3 and magn<4:
    print("Leve (ligeramente perceptible).")
elif magn>4 and magn<5:
    print("Moderado  (sentido por personas, pero generalmente no causa daños).")
elif magn>5 and magn<6:
    print("Fuerte (puede causar daños en estructurasdébiles).")
elif magn>=6 and magn<7:
    print("Muy Fuerte (puede causar daños significativos).")
elif magn>=7:
    print("Extremo (puede causar graves daños a gran escala). ")
else:
    print("No se nota")