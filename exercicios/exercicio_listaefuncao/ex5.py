#gerar lista de quadrados
def numeros_quadrados (n):
    quadrados = []
    for i in range(1, n+1):
        quadrados.append(i**2)
    return quadrados

n = 4
print(numeros_quadrados(n))