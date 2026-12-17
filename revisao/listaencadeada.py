class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None

class ListaEncadeada:
    def __init__(self):
        self.inicio = None

    def lista_vazia(self):
       return self.inicio is None

    def inserir_inicio(self, valor):
        novo_no = No(valor)
        novo_no.proximo = self.inicio
        self.inicio = novo_no

    def inserir_fim(self, valor):
        novo_no = No(valor)

        if self.inicio is None:
            self.inicio = novo_no
            return

        atual = self.inicio
        while atual.proximo is not None:
            print("Ainda não é o último. Estou no valor: ", atual.valor)
            atual = atual.proximo

        print("Cheguei no último nó:", atual.valor)
        atual.proximo = novo_no

    def exibir(self):
        atual = self.inicio 
        while atual is not None:
            print(atual.valor, end=" -> ") 
            atual = atual.proximo
        print("None")

lista_enc = ListaEncadeada()
lista_enc.inserir_fim(10)      


def exibir(self):
    atual = self.inicio
    while atual is not None:
       print(atual = atual.valor, end = "->" )
       atual = atual.proximo


def exibir(self):
    atual = self.inicio
    while atual is not None:
        print(atual.valor, end="->")
        atual = atual.proximo
    print("None") 


class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None

class Lista_Encadeada:
    def __init__(self):
        self.inicio = None

    def inserir_valor(self, valor):
        novo_no = No()
        novo_no.proximo = self.inicio
        self.inicio = novo_no

    def inserir_fim(self, valor):
        novo_no = No(valor)

        if self.inicio is None:
            self.inicio = novo_no
            return

        atual = self.inicio
        while atual.proximo is not None:
            print("Ainda não é o último. Estou em: ", atual.valor)
            atual = atual.proximo

        print("último nó: ", atual.valor)
        atual.proximo = novo_no

        


    def inserir_fim(self, valor):
        novo_no = No(valor)

        if self.inicio is None:
            self.inicio = novo_no
            return

        atual = self.inicio
        while atual.proximo is not None:
            print("Ainda não é o último. Estou no valor: ", atual.valor)
            atual = atual.proximo

        print("Cheguei no último nó:", atual.valor)
        atual.proximo = novo_no