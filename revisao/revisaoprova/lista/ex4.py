#Dada uma lista qualquer, use for para contar quantos elementos ela tem sem usar len()
lista = [1,2,3,4,5]

contador = 0

for elemento in lista:
    contador += 1
    
print(contador)