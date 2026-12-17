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