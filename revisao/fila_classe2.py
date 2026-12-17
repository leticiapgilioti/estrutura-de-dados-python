class Fila:
    def __init__(self):
        self.clientes = []

    def inserir(self, nome):
        self.clientes.append(nome)

    def atender(self):
        if len(self.clientes) > 0:
            print("Atendendo: ", self.clientes.pop(0))
        else:
            print("A fila está vazia")

    def mostrar_fila(self):
        print("Fila: ",self.clientes)

    def proximo_cliente(self):
        if len(self.clientes) > 0:
            print("Próximo cliente: ",self.clientes[0])
        else:
            print("Fila vazia")

fila = Fila()

fila.inserir("Ana")
fila.inserir("Carlos")
fila.inserir("Eduardo")
fila.inserir("Matheus")
fila.inserir("Leticia")

fila.atender()
fila.atender()

fila.mostrar_fila()

fila.proximo_cliente()
