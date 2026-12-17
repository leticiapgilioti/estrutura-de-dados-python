#Dada a lista numeros = [3, 7, 1, 9, 4, 6, 2], use um for pra imprimir cada número e se ele é par ou ímpar.

numeros = [3, 7, 1, 9, 4, 6, 2]
contador = 0 

for n in numeros:
    if n % 2 == 0:
        print (f"{n} É um número par.")
        contador += 1
    else:
        print(f"{n} É impar.")
        contador += 1

    