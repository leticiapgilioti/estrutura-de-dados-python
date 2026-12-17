alunos = {
    "Ana": 8,
    "Carlos": 5,
    "Marina": 7,
    "João": 4
}

for nome, nota in alunos.items():
    if nota >=6:
        print(f"{nome}, sua nota foi {nota} e está APROVADO!")
    
    else:
        print(f"{nome}, sua nota foi {nota} e está REPROVADO")

