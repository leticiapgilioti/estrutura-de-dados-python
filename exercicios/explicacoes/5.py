x = [5]
print(id(x))
x.append(10)
print(id(x))
#o resultado obtido foi o id de cada, e ambos id1s são iguais, pois o append nao cria um novo objeto,
#apenas adiciona um valor na lista original.