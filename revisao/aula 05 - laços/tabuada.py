#Peça um número ao usuário e exiba a tabuada completa dele (1 a 10).

numero = (int(input("Digite um número inteiro: ")))

for i in range(1,11):
    print(f"{numero} x {i} = {numero * i}")