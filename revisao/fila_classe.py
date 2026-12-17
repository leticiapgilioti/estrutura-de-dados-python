class Fila:
    def __init__(self):
        self.clientes = []

    def inserir(self, nome):
        self.clientes.append(nome)

    def atender(self):
        if len(self.clientes) > 0:
            print(f"Atendendo: {self.clientes.pop(0)}")
        else:
            print("Fila está vazia")

    def mostrar_fila(self):
        print("Fila:", self.clientes)

    def proximo_cliente(self):
        if len(self.clientes) > 0:
            print("Próximo cliente: ",self.clientes[0])
        else:
            print("Fila vazia")

fila = Fila()

fila.inserir("Ana")
fila.inserir("Carla")
fila.inserir("Leticia")
fila.inserir("Eduardo")
fila.inserir("Daniela")

fila.atender()

fila.mostrar_fila()

fila.proximo_cliente()
