a = [10]
b = a
b[0] = 30

print(a)
print(b)
 # o resultado obtido foi: [30] e [30], pois se trata de uma lista, que é mutavel. A variável a era 10. 
 #Então quando alteramos a variável b, que referenciou a variavel a em (b =a), a variável também foi alterada para 30.