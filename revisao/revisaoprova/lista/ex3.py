#Repita o exercício 2 usando while ao invés de for.
lista = [10,20,30,40,50]

soma = 0
i = 0

while i < len(lista):
    soma += lista[i]
    i += 1

print(soma)