ano = int(input("Digite um ano: "))

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0): 
    #se o resultado da divisão do ano / 4 for = 0 E o resultado da divisão por 100 tbm, for diferente ou igual a 0. Ou o resultado da divisão de 400 = 0, é bissexto.
    print("Este é um ano bissexto. ")
else:
    print("Este não é um ano bissexto. ")