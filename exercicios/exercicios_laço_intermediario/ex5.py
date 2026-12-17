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