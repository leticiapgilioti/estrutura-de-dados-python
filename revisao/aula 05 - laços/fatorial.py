#Leia um número e calcule seu fatorial. Ex: fatorial de 5 = 5×4×3×2×1 = 120.

numero = (int(input("Digite um número: ")))
fatorial = 1

for i in range(1, numero + 1):

    fatorial += i

print(f"Fatorial de {numero} é {fatorial}")