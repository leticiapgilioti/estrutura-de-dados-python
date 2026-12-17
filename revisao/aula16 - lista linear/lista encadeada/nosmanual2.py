#Crie três objetos da classe No com os valores 100, 200 e 300.

#Depois, conecte os nós manualmente e percorra a sequência usando while.

class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None

no1 = No(100)
no2 = No(200)
no3 = No(300)

no1.proximo = no2
no2.proximo = no3

atual = no1

while atual != None:
    print(atual.valor)
    atual = atual.proximo
