#Dado um dicionário com 4 chaves, remova uma com del e outra com .pop(). Qual a diferença entre os dois?

dict = {"Chave1": "1", "Chave2": "2", "Chave3": "3", "Chave4": "4"}

del dict["Chave1"]
print(dict)
valor = dict.pop("Chave2")
print(valor)