#remover valores repetidos mantendo ordem

def repetidos (lista):
    resultado = []
    for valor in lista:
        if valor not in resultado:
            resultado.append(valor)
    return resultado

valores = [1,2,2,3,4,4,5,6,1]
print(repetidos(valores))