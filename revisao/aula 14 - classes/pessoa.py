#Crie a classe Pessoa com __init__ recebendo nome e idade. Adicione um método apresentar() que imprime "Olá, meu nome é [nome] e tenho [idade] anos." Crie dois objetos e chame o método.

class Pessoa:
    def __init__(self, nome, idade):
        self.nome = nome
        self.idade = idade

    def apresentar(self):
        print(f"Olá, meu nome é {self.nome},e tenho {self.idade} anos. ") 

Pessoa1 = Pessoa("Letícia", 20)
Pessoa1.apresentar()