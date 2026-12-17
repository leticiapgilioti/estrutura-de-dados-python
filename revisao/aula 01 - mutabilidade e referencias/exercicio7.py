def altera_lista(l):
    l = [10, 20]  # O que acontece com a referência local aqui?

minha_lista = [1, 2]
altera_lista(minha_lista)
print(minha_lista)