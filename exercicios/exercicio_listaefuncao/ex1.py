#soma de valores acima de um limite

def soma_limite(lista, limite):
    soma = 0
    for valor in lista:
        if valor > limite:
            soma += valor
    return soma

numeros = [10,14,2,7,9]
limite = 10

resultado = soma_limite(numeros, limite)
print(resultado)

















