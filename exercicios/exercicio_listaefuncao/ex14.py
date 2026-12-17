#rotacionar lista N vezes

def rotacionar_lista(lista, n):

#aqui eu uso o resto da divisão p garantir que n não seja maior que o tamanho da lista
    n = n % len(lista)

#pego a lista a paratir da posição n até o final e junto com o começo da lista até n, isso faz a rotação
    resultado = lista [n:] + lista [:n]

    return resultado

lista = [1,2,3,4]
print(rotacionar_lista(lista, 2))