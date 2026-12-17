#verificar se o valor existe:

def valor_existente (lista, valor):
    for i in lista:
       if i == valor:
           return True
    return False

lista = [1,2,3,4,5,6,7]
print(valor_existente(lista, 4))
print(valor_existente(lista, 10))