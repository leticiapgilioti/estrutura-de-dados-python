#Percorra a lista [3, 17, 5, 9, 1, 23, 8] com for e encontre o maior valor sem usar max().
lista = [3, 17, 5, 9, 1, 23, 8]

maior = lista[0]

for num in lista:
    if num > maior:   
        maior = num
print(maior)
