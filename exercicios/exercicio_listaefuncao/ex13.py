#encontrar segundo maior

def segundo_maior(lista):
    
    maior = lista[0]

    for valor in lista:
        if valor > maior:
            maior = valor

    segundo = lista[0]

    for valor in lista:
        if valor > segundo and valor < maior:
            segundo = valor

    return segundo

lista = [5,2,8,4,9]
print(segundo_maior(lista))