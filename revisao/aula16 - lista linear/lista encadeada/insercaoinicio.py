#Use a classe ListaEncadeada e insira os valores 30, 20 e 10 no início.
#Depois, exiba o resultado.
#Resultado esperado:
#10 -> 20 -> 30 -> None


class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None

class ListaEncadeada:
    def __init__(self):
        self.inicio = None

    def esta_vazia(self):
        return self.inicio is None

    def inserir_inicio(self, valor):
        novo_no = No(valor)
        novo_no.proximo = self.inicio
        self.inicio = novo_no

    def exibir(self):
        atual = self.inicio
        while atual is not None:
            print(atual.valor, end =" ->")
            atual = atual.proximo
        print("None")

lista_enc = ListaEncadeada()
lista_enc.inserir_inicio(30)
lista_enc.inserir_inicio(20)
lista_enc.inserir_inicio(10)

lista_enc.exibir()

