x = [1,2]
y = x
y = y + [3]

print(x)
print(y)
#o resultado obtido foi: [1,2] e [1,2,3], pois a variavel y referenciou a variavel x, e em seguida foi adicionado
#o valor de 3, na lista de y. Por isso, quando imprimimos o valor de x, é somente o valor original, mas quando 
#imprimimos o valor de y, o valor de 3 foi adicionado a lista original, e por isso é [1,2,3]. Mas o id de x e y
#são diferefentes, pois a operação de adição deveria ser "+=" para ser no mesmo objeto. 