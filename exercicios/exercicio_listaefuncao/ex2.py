#substituir valores negativos

def numeros_negativos (lista): 
    for i in range(len(lista)):
        if lista[i] < 0:
            lista [i] = 0
    return lista
    
numeros = [2,4,-5,-7,6,3]
print(numeros_negativos(numeros))