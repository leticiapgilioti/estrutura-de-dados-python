numero_secreto = 7
tentativas = 0

palpite = int(input("Digite um número: "))

while palpite != numero_secreto:
    tentativas += 1

    if palpite > numero_secreto:
        print("Muito alto")
    else:
        print("Muito baixo")

    palpite = int(input("Digite outro número: "))

tentativas += 1

print("Parabéns! Você acertou!")
print("Tentativas:", tentativas)