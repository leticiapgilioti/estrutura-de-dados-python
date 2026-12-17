#Exercício 2 — Contagem de pares e ímpares
#Peça 10 números ao usuário utilizando um for.

#Ao final, mostre:

#quantos números são pares;
#quantos números são ímpares.

pares = 0
impares = 0

for i in range(10):
    numero = int(input("Digite um número: "))

    if numero % 2 == 0:
        pares +=1

    else:
        impares +=1

    print("Quantidade de pares: ", pares)
    print("Quantidade de impares: ", impares)