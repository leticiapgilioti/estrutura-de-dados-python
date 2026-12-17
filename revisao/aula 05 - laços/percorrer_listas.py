#Dada a lista frutas = ["maçã", "banana", "uva", "laranja"], imprima cada fruta com seu número de ordem (1, 2, 3...).

frutas = ["maçã", "banana", "uva", "laranja"]

for indice, frutas in enumerate(frutas):
    print(f"índice: {indice}, Fruta: {frutas}")