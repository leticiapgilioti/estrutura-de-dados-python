numero_secreto = 42

while True:
    numero = int(input("Digite um número: "))

    if numero == numero_secreto:
        print("Você acertou! Parabens!")
        break
    if numero < numero_secreto:
        print("O valor é maior.Tente novamente")
    else:
        print("O valor é menor. Tente novamente")

    