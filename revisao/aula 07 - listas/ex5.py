numeros = [10, 21, 4, 45, 66, 93, 11]

pares = []
impares = []


for n in numeros:
    if n % 2 == 0:
        pares.append(n)
    else:
        impares.append(n)

print(f"pares: {pares} contador: ", len(pares))
print(f"impares: {impares} contador: ", len(impares))




