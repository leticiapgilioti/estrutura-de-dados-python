#Exercício 3 — Tabuada com parada
#Peça ao usuário um número inteiro.

#Mostre a tabuada de 1 a 10, mas interrompa a repetição com break quando o resultado da multiplicação ultrapassar 50.

numero = int(input("Digite um número inteiro: "))

for i in range(1,11,1):
    resultado = numero * i
    
    if resultado > 50:
        break
 
    print(f"{numero} x {i} = {numero * i}")

#esse já foi mais dificinho