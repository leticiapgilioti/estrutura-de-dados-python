#Crie uma função para cadastrar um aluno e adicioná-lo a uma lista.
#Utilize um menu com while para permitir ao usuário:
#Cadastrar aluno;
#Listar todos os alunos cadastrados;
#Encerrar o programa

class Aluno:
    def __init__(self, nome, idade, curso):
        self.nome = nome
        self.idade = idade
        self.curso = curso

alunos = []

def cadastrar_aluno():
    nome = input("nome: ")
    idade = int(input("Idade: "))
    curso = input("Curso: ")

    aluno = Aluno(nome, idade, curso)
    alunos.append(aluno)
    print("Aluno cadastrado com sucesso! ")

def listar_alunos():
    if len(alunos) == 0:
        print("Aluno não encontrado.")
    else:
        for aluno in alunos:
            print(f"Nome: {aluno.nome}")
            print(f"Idade: {aluno.idade}")
            print(f"Nome: {aluno.curso}")
            print("-----------------")

def menu():
    while True:
        opcao = int(input("""-----MENU----- 
        1 - Cadastrar Aluno
        2 - Listar todos os alunos
        3 - Fechar o programa
        
        Opção: """))

        if opcao == 1:
            cadastrar_aluno()
        elif opcao == 2:
            listar_alunos()
        elif opcao == 3:
            print("Fechando o programa")
            break
menu()





