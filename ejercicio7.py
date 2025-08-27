palabra=input("Ingrese una palabra ")

if palabra[-1] in "AaEeIiOoUu":
    palabra += "!"
print(f"Queda como, {palabra}")