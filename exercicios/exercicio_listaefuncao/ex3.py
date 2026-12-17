# contar valores dentro de um intervalo

def intervalo(lista, minimo, maximo):
    contador = 0
    for valor in lista:
        if minimo <= valor <= maximo:
            contador += 1
    return contador

numeros = [3,4,5,6,7,8]
print(intervalo(numeros, 2,5))



