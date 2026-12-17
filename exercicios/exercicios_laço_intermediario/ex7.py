nomes = ["Ana", "Carlos", "João", "Marina"]
notas = [8.5, 6.0, 9.2, 7.1]

for nomes, notas in zip(nomes, notas):
    print(f"{nomes} tirou {notas}")