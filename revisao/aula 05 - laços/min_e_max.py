#Leia 5 números do usuário, armazene em uma lista e depois encontre o maior e o menor SEM usar max() ou min().

lista = []

for n in range(5):
    numero = int(input("Digite um número: "))
    lista.append(numero)

maior = lista[0]
menor = lista[0]

for num in lista:
    if num > maior:
        maior = num     
    if num < menor:
        menor = num

print(f"O maior é {maior}")
print(f"O menor é {menor}")