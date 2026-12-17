soma = 0
contador = 0

for numero in range(1,101):
    if numero % 3 == 0:
        soma += numero
        contador +=1

print("Soma: ", soma)
print("Divisível por 3", contador)
