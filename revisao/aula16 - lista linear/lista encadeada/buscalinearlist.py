#Crie uma lista de nomes e faça uma busca linear para encontrar um nome informado.

#Durante a busca, mostre no print cada posição analisada.

nomes = ["Carlos", "Letícia", "Eduardo"]

nome_procurado = input("Digite um nome: ")

encontrado = False

for i in range(len(nomes)):
    print(f"Analisando a posição {i}: {nomes[i]}")
    if nome_procurado == nomes[i]:
        print("Encontrado na posição ",i)
        encontrado = True
        break
    else:
        print("Não encontrado")
