#agrupar por paridade
def grupo_pares(lista):

    pares = []
    impares = []

    for valor in lista:

        if valor % 2 == 0:
            pares.append(valor) #p adicionar na lista de pares

        else:
            impares.append(valor) #p adicionar na lista de impares

    resultado = pares + impares
    return resultado
    
lista = [2,3,1,4,5,7,8,6]
print(grupo_pares(lista))