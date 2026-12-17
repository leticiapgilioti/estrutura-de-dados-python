#Exercício 1:O programa deve:

#somar todos os números digitados;
#parar quando o usuário digitar 0.
#No final, mostre:

#a soma total;
#quantos números foram digitados (sem contar o 0).

soma = 0
quantidade = 0 

for i in range(20):
    numero = int(input("Digite um número inteiro: "))

    if numero == 0:
        break

    soma += numero
    quantidade += 1

print("Soma: ", soma)
print("Quantidade: ", quantidade)