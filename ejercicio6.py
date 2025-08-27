import statistics
import random

numeros = [random.randint(1, 20) for _ in range(10)]
print("Lista de números:", numeros)

media = statistics.mean(numeros)
mediana = statistics.median(numeros)

moda = statistics.multimode(numeros)

print("Media:", media)
print("Mediana:", mediana)
print("Moda(s):", moda)