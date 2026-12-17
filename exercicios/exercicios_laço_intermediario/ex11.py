maior = 0
menor = 0

for i in range(5):
    numero = int(input("Digite um numero: "))

    if i == 0:
        maior = numero
        menor = numero
    else:
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero

print(f"O maior número é: {maior}.")
print(f"O menor número é: {menor}")
      