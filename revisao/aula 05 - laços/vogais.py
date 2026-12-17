#Leia uma palavra e conte quantas vogais ela tem usando um laço.

palavra = input("Digite uma palavra: ").lower()
vogais = "aeiou"
contador = 0

for letra in palavra:
    if letra in vogais:
        contador += 1

print(f"Quantidade de vogais: {contador}")