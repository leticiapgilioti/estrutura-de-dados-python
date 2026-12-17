#Exercício 1 - Criar uma agenda utilizando dicionário e lista em Python.
#Informações importantes: agenda de contatos que armazene o código, nome e telefone de cada contato.
#ela tem que INSERIR CONTATO, MOSTRAR TODOS OS CONTATOS, BUSCAR CONTATO, EDITAR CONTATO, ORDENAR CONTATOS POR NOME, APAGAR CONTATO, SAIR.

#DICA: explore diferentes formas de ordenar os contatos, adicione mais 
#validações,como verificar se o código já existe antes de inserir.

contatos = []
def ordenar_nome(contato):
    return contato['nome']

def inserir_contato():
    input("Você escolheu adicionar um contato. Clique Enter para continuar.")
    codigo = int(input("Digite o código do contato:"))
    nome = input("Nome: ")
    telefone = input("Número de telefone: ")
    contatos.append({'codigo': codigo, "nome": nome, "telefone":telefone})
    contatos.sort(key=ordenar_nome)
    print("\nContato atualizado com sucesso!")

def meus_contatos():
    print("Meus contatos: ")
    for contato in contatos:
        print(f"{contato['codigo']} -- {contato['nome']} -- {contato['telefone']}")
    
def buscar_contato():
    busca = (input("Buscar contato pelo nome: "))
    encontrado = False
    for contato in contatos:
        if busca == contato['nome']:
            print(f"Contato encontrado: {contato['codigo']} -- {contato['nome']} -- {contato['telefone']}")
            encontrado = True
    if not encontrado:
        print("Contato não encontrado.Tente novamente.")
       
def editar_contato():  
    input("Você escolheu editar contato. Quais dos contatos deseja editar?(Clique enter para aparecer)")
    for contato in contatos:
        print(f"{contato['codigo']} -- {contato['nome']}")

    codigo = int(input("Digite o código do contato que deseja editar: "))

    for contato in contatos:
        if contato["codigo"] == codigo:
            print(f"------{contato['nome']}------")
            campo = int(input("""O que deseja editar: 
1 - Nome
2 - Telefone

Opção: """))

            if campo == 1:
                contato["nome"] = input ("Novo nome: ")
                contatos.sort(key=ordenar_nome)
                print ("Nome atualizado com sucesso!")
            elif campo == 2:
                contato["telefone"] = input ("Novo telefone: ")
                contatos.sort(key=ordenar_nome)
                print("Telefone atualizado com sucesso!")
            break
     
def apagar_contato(): 
    input("Você escolheu apagar um contato. Quais dos contatos deseja excluir?(Clique enter para aparecer)")
    for contato in contatos:
        print(f"{contato['codigo']} -- {contato['nome']}")

    codigo = int(input("Digite o código do contato que deseja apagar: "))
    for contato in contatos:
        if contato["codigo"] == codigo:
            contatos.remove(contato)
            print("Código apagado com sucesso! ")

def sair():
    print("Fechando a agenda...")

def menu():
    while True:
        opcao = (int(input("""     -------AGENDA-------

        Selecione uma opção:
        1 - Adicionar um contato
        2 - Meus contatos
        3 - Buscar contato
        4 - Editar contato
        5 - Apagar contato
        0 - Sair

    Opção: """)))

        if opcao == 1:
            inserir_contato()
        elif opcao == 2:
            meus_contatos()
        elif opcao == 3:
            buscar_contato()
        elif opcao == 4:
            editar_contato()
        elif opcao == 5:
            apagar_contato()
        elif opcao == 0:
            sair()
            break
        else:
            print("Opção inválida.")
menu()
