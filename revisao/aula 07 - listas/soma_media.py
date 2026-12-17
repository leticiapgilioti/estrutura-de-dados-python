#Dada uma lista de notas [7.5, 8, 6, 9.5, 5], calcule a soma total e a média usando um laço. Não use sum().

notas = [7.5, 8, 6, 9.5, 5]
soma = 0

for nota in notas:
    soma += nota

media = soma/len(notas)

print(f"media: {media}")
print(f"soma: {soma}")