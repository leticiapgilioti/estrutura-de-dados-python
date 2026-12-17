#Peça um número ao usuário. Use for para verificar se esse número está na lista [4, 8, 15, 16, 23, 42]. Imprima "Encontrado" ou "Não encontrado".
lista = [4,8,15,16,23,42]

numero = int(input("Digite um número: "))

for n in lista:
    if numero in lista:
        print("Encontrado")
        break

    else:
        print("Não encontrado")
        break