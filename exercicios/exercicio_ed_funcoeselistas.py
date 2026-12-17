#1 - soma de valores acima de um limite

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

#2 - substituir valores negativos

def numeros_negativos (lista): 
    for i in range(len(lista)):
        if lista[i] < 0:
            lista [i] = 0
    return lista
    
numeros = [2,4,-5,-7,6,3]
print(numeros_negativos(numeros))

#3 - contar valores dentro de um intervalo

def intervalo(lista, minimo, maximo):
    contador = 0
    for valor in lista:
        if minimo <= valor <= maximo:
            contador += 1
    return contador

numeros = [3,4,5,6,7,8]
print(intervalo(numeros, 2,5))

#4 - multiplicar todos os elementos.
def lista_antiga (lista, numero):
    lista_nova = []

    for valor in lista:
        lista_nova.append(valor*numero)

    return lista_nova

numeros = [3,4,5,7,2]
resultado = lista_antiga(numeros,2)

print(numeros, " - Lista antiga")
print(resultado, "Lista atual em dobro")

#5- gerar lista de quadrados
def numeros_quadrados (n):
    quadrados = []
    for i in range(1, n+1):
        quadrados.append(i**2)
    return quadrados

n = 4
print(numeros_quadrados(n))

#6- verificar se o valor existe:

def valor_existente (lista, valor):
    for i in lista:
       if i == valor:
           return True
    return False

lista = [1,2,3,4,5,6,7]
print(valor_existente(lista, 4))
print(valor_existente(lista, 10))

#7- contar valores maiores que a media

def acima_media(lista):
    media = sum(lista) / len(lista)

    contador = 0
    for valor in lista:
        if valor > media:
            contador += 1 

    return contador

valores = [10,20,30,40,50,60]
print(acima_media(valores))

#8 - remover valores repetidos mantendo ordem

def repetidos (lista):
    resultado = []
    for valor in lista:
        if valor not in resultado:
            resultado.append(valor)
    return resultado

valores = [1,2,2,3,4,4,5,6,1]
print(repetidos(valores))

#9- interseção de listas
def intersecao(lista1, lista2):
    resultado = []
    for valor in lista1:
        if valor in lista2 and valor not in resultado:
            resultado.append(valor)
    return resultado

l1 = [1,2,3,4,5]
l2 = [2,3,4,5,6,7]
print(intersecao(l1,l2))

#10 -diferença de listas
def diferença_lista(lista1, lista2):
    resultado = []
    for valor in lista1:
        if valor not in lista2 and valor not in resultado:
            resultado.append(valor)
    return resultado

l1 = [1,2,3,4,5,6]
l2 = [3,4,5,6,7,8]
print(diferença_lista(l1,l2))

#11- compactar lista

def compactar_lista(lista):
    if not lista:  
        return []
    
    resultado = []
    atual = lista[0]
    contador = 1
    
    for valor in lista[1:]:
        if valor == atual:
            contador += 1  
        else:
            resultado.append((atual, contador))  
            atual = valor
            contador = 1 
    
    resultado.append((atual, contador))
    return resultado

lista = [1, 1, 1, 2, 2, 3]
print(compactar_lista(lista))

#12 - expandir lista compactada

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

#13 - encontrar segundo maior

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

#14- rotacionar lista N vezes

def rotacionar_lista(lista, n):

#aqui eu uso o resto da divisão p garantir que n não seja maior que o tamanho da lista
    n = n % len(lista)

#pego a lista a paratir da posição n até o final e junto com o começo da lista até n, isso faz a rotação
    resultado = lista [n:] + lista [:n]

    return resultado

lista = [1,2,3,4]
print(rotacionar_lista(lista, 2))

#15 - agrupar por paridade
def grupo_pares(lista):

    pares = []
    impares = []

    for valor in lista:

        if valor % 2 == 0:
            pares.append(valor) #p adicionar na lista de pares

        else:
            impares.append(valor) #p adicionar na lista de impares

    resultado = pares + impares
    return resultado
    
lista = [2,3,1,4,5,7,8,6]
print(grupo_pares(lista))
