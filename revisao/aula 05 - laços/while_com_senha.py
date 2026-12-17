#Use um while que fica pedindo uma senha até o usuário digitar "python123". Quando acertar, exiba "Acesso liberado!".

while True:
    senha = input("Digite a senha: ")

    if senha == "Python123":
        print("Acesso liberado!")
        break
    else:
        print("Senha incorreta. Tente novamente.")