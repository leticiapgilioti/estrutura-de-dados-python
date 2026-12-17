#interseção de listas
def intersecao(lista1, lista2):
    resultado = []
    for valor in lista1:
        if valor in lista2 and valor not in resultado:
            resultado.append(valor)
    return resultado

l1 = [1,2,3,4,5]
l2 = [2,3,4,5,6,7]
print(intersecao(l1,l2))