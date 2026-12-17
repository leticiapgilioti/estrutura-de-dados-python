#contar valores maiores que a media

def acima_media(lista):
    media = sum(lista) / len(lista)

    contador = 0
    for valor in lista:
        if valor > media:
            contador += 1 

    return contador

valores = [10,20,30,40,50,60]
print(acima_media(valores))