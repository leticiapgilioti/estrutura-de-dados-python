#Pegue uma lista dada e modifique-a através de cinco ações específicas:

#Alterar elemento:  Altere o segundo elemento de uma lista para 200 e imprima a lista atualizada.
#Adicionar elemento:  Adicione 600 ao final de uma lista e imprima a nova lista.
#Inserir elemento:  Insira o valor 300 na terceira posição (índice 2) de uma lista e imprima o resultado.
#Remover elemento (por valor):  Remova o elemento 600 da lista e imprima a lista.
#Remover elemento (por índice):  Remove o elemento no índice 0 da lista e imprime a lista.
#Objetivo do exercício: Listas em Python são mutáveis , ou seja, podem ser alteradas após sua criação. Este exercício demonstra as diversas maneiras de "remodelar" seus dados dinamicamente durante a execução.

#Entrada fornecida: 

lista_inicial = [100, 50, 400, 500]

lista_inicial[1] = 200
print(lista_inicial)

lista_inicial.append(600)
print(lista_inicial)

lista_inicial.insert(2, 300)
print(lista_inicial)

lista_inicial.remove(600)
print(lista_inicial)

lista_inicial.pop(0)
print(lista_inicial)