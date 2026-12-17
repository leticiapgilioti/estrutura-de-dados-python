#Crie uma lista de nomes e faça uma busca linear para encontrar um nome informado.

#Durante a busca, mostre no print cada posição analisada.

nomes = ["Pedro", "Larissa", "Letícia", "Eduardo"]

nome_encontrado = input("Digite um nome: ")

encontrado = False

for i in range(len(nomes)):
    print(f"Analisando a posição {i}: {nomes[i]}")
    if nome_encontrado == nomes[i]:
        print("Nome encontrado na posição :",i)
        encontrado = True
        break
    else:
        print("Nome não encontrado")