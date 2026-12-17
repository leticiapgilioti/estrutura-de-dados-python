#exercicio 1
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

#exercicio 2 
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

#exercicio 3
numero = int(input("Digite um número inteiro: "))

for i in range(1,11,1):
    resultado = numero * i
    
    if resultado > 50:
        break
 
    print(f"{numero} x {i} = {numero * i}")

#exercicio 4
soma = 0

for i in range(8):
    numero = float(input("Digite um numero: "))

    if numero < 0:
        continue

    soma += numero

print ("A soma dos números posistivos é: ", soma)

#exercicio 5
palavra = str(input("Digite uma palavra: "))

vogais = 0
consoantes = 0

for letra in palavra:
    if letra in "aeiou":
        vogais += 1
    else:
        consoantes +=1

print("Vogais", vogais)
print("Consoantes:", consoantes)

#exercicio 6
compras = ["arroz", "feijão", "macarrão", "leite", "pão"]

for numero, item in enumerate(compras):
    print(numero, item)

#exercicio 7
nomes = ["Ana", "Carlos", "João", "Marina"]
notas = [8.5, 6.0, 9.2, 7.1]

for nomes, notas in zip(nomes, notas):
    print(f"{nomes} tirou {notas}")

#exercicio 8
numero = int(input("Digite um número: "))

if numero <0:
    print("Número inválido. Digite um número maior que 0.")

while numero >=0:
    print(numero)
    numero -=1

#exercicio 9
soma = 0
contador = 0

for numero in range(1,101):
    if numero % 3 == 0:
        soma += numero
        contador +=1

print("Soma: ", soma)
print("Divisível por 3", contador)

#exercicio 10
alunos = {
    "Ana": 8,
    "Carlos": 5,
    "Marina": 7,
    "João": 4
}

for nome, nota in alunos.items():
    if nota >=6:
        print(f"{nome}, sua nota foi {nota} e está APROVADO!")
    
    else:
        print(f"{nome}, sua nota foi {nota} e está REPROVADO")

#exercicio 11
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

#exercicio 12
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

#desafio
nomes = []
nome = ""

while nome != "fim":
    nome = input("Digite um nome: ")

    if nome != "fim":
        nomes.append(nome)

print("Nomes digitados:")
for n in nomes:
    print(n)

print("Quantidade:", len(nomes))

print("Numerados:")
for i, n in enumerate(nomes):
    print(i + 1, n)
      