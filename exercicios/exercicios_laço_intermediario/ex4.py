soma = 0

for i in range(8):
    numero = float(input("Digite um numero: "))

    if numero < 0:
        continue

    soma += numero

print ("A soma dos números posistivos é: ", soma)