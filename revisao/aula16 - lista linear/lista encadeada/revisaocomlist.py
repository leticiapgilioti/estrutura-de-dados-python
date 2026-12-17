#Crie uma lista com cinco números inteiros. Depois:

#adicione um número ao final;
#insira um número na posição 0;
#remova um número específico;
#mostre a lista final.
#Explique, em comentário, qual dessas operações pode exigir deslocamento de elementos.

lista = [1,2,3,4,5]

lista.insert(0, 6)
lista.remove(2)
print(lista)
#o insert, pois ele faz com que os outros elementos se desloquem.

