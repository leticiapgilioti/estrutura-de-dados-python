#Atributos: contaCorrente, titular e saldo.
#Método: depositar (validar se o valor é positivo).
#Método: sacar (validar se tem saldo suficiente).
#Método: mostrarSaldo.

class Saldo:
    def __init__(self, contaCorrente, titular, saldo):
        self.contaCorrente = contaCorrente
        self.titular = titular
        self.saldo = saldo

    def depositar(self):
        valor = float(input("Digite o valor que deseja depositar: "))

        if valor > 0:
            self.saldo += valor
            print("Depósito realizado com sucesso!")
        else:
            print("O valor tem que ser positivo para depositar.")

    def sacar(self):
        saque = float(input("Digite o valor que deseja sacar: "))

        if saque > self.saldo:
            print("Saldo insuficiente.")
        else:
            self.saldo -= saque
            print("Saque realizado com sucesso!")

    def mostrar_saldo(self):
        print("\n------ DADOS DA CONTA ------")
        print("Conta Corrente:", self.contaCorrente)
        print("Titular:", self.titular)
        print("Saldo: R$", self.saldo)


# Criando a conta
conta = Saldo("12345-6", "Letícia", 4000)


def menu():
    while True:
        opcao = int(input("""
------- MENU -------
1 - DEPOSITAR
2 - SACAR
3 - MOSTRAR SALDO
4 - ENCERRAR

Opção: """))

        if opcao == 1:
            conta.depositar()

        elif opcao == 2:
            conta.sacar()

        elif opcao == 3:
            conta.mostrar_saldo()

        elif opcao == 4:
            print("Programa encerrado.")
            break

        else:
            print("Opção inválida!")


menu()
                
        
        