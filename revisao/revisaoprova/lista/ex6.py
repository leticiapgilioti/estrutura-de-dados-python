#Faça o mesmo do exercício 5, mas encontre o menor valor sem usar min().
lista = [3, 17, 5, 9, 1, 23, 8]

minimo = lista[0]

for num in lista:
    if num < minimo:
        minimo = num
print(minimo)