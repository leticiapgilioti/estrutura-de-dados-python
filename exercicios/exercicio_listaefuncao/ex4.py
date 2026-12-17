#multiplicar todos os elementos.
def lista_antiga (lista, numero):
    lista_nova = []

    for valor in lista:
        lista_nova.append(valor*numero)

    return lista_nova

numeros = [3,4,5,7,2]
resultado = lista_antiga(numeros,2)

print(numeros, " - Lista antiga")
print(resultado, "Lista atual em dobro")