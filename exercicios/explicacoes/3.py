a = (10,) #se nao tiver a virgula, dá erro pq a tupla exige a virgula.
b = a
b += (5,)

print(a)
print(b)
#o resultado obtido foi: (10,) e (10,5), pois se trata de uma tupla, ou seja, é imutável. 
#A variável b referenciou a a, e em seguida adicionou mais um valor (o 5), junto com a varíavel a. 
#Então quando imprimos o valor de a, é somente 10, pois esse era o valor original. 
#E quando imprimimos o valor de b, é (10,5), pois adicionamos o valor de 5 junto a variável a.