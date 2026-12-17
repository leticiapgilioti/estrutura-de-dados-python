#compactar lista

def compactar_lista(lista):
    if not lista:  # lista vazia
        return []
    
    resultado = []
    atual = lista[0]
    contador = 1
    
    for valor in lista[1:]:
        if valor == atual:
            contador += 1  # mesma sequência, incrementa contador
        else:
            resultado.append((atual, contador))  # salva a sequência anterior
            atual = valor
            contador = 1  # reinicia contador para novo valor
    
    # adiciona a última sequência
    resultado.append((atual, contador))
    return resultado

# Teste
lista = [1, 1, 1, 2, 2, 3]
print(compactar_lista(lista))  # Saída: [(1, 3), (2, 2), (3, 1)]

###3testar