#Mesmo da lista acima, mas imprima apenas os ímpares. Use while.

lista= [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
numero = 0

i = 0

while i < len(lista):
    if lista[i] % 2 != 0:
        print(lista[i])
    i += 1