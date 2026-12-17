#diferença de listas
def diferença_lista(lista1, lista2):
    resultado = []
    for valor in lista1:
        if valor not in lista2 and valor not in resultado:
            resultado.append(valor)
    return resultado

l1 = [1,2,3,4,5,6]
l2 = [3,4,5,6,7,8]
print(diferença_lista(l1,l2))