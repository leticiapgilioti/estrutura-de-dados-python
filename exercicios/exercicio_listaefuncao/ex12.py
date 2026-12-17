#expandir lista compactada

def lista_expandida(lista_compactada):
    if not lista_compactada:
        return[]
    
    resultado = []

    for valor, quantidade in lista_compactada:
        for i in range(quantidade):
            resultado.append(valor)

    return resultado

lista = [(1,3), (2,2), (3,1)]
print(lista_expandida(lista))