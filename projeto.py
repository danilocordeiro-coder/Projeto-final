# Lista para o banco de dados de usuários
usuarios = []

# Função para cadastrar usuários
def cadastrar():
    print("\n---Cadastro de usuário---")

    nome = input("Digite seu nome: ")
    idade = int(input("Digite sua idade: "))
    email = input("Digite seu email: ")

# Criando dicionario dos dasdos do usuários
    usuario = {
        "nome": nome,
        "idade": idade,
        "email": email
    }
    usuarios.append(usuario)
    print("Usuário cadastrado com sucesso!")

# Função para listar usuários
def listar():
    print("\n--- Lista de Usuário ---")
    if len(usuarios) == 0:
        print("Nenhum usario cadastrado")
        return

    for i, user in enumerate (usuarios):
        print(f"\nUsuário {i + 1}")
        print(f"Nome: {user['nome']}")
        print(f"Idade: {user['idade']}")
        print(f"Email: {user['email']}")

# Função para buscar usuários
def budcar():
    print("\n--- Buscar Usuário ---")
    nome_busca = input("Digite o nome: ")
    encontrado = False

    for user in usuarios:
        if user["nome"].lower() == nome_busca.lower():
            print("\nUsuário encontrado:")
            print(f"Nome: {user['nome']}")
            print(f"Idada: {user['idade']}")
            print(f"Email: {user['email']}")
            encontrado - True

    if not encontrado:
        print("Usuário não encontrado.")

# Função para atualizar usuários
def atualizar():
    print("\n--- Atualizar usuário ---")
    nome_busca = input("Digite o nome do usuário: ")
    for user in usuarios:
        if user ["nome"].lower() == nome_busca.lower():
            print("Digite os novod dados:")
            user["nome"] = input("Novo nome: ")
            user["idade"] = int(input("Nova idade: "))
            user["email"] = input("Novo email: ")
            print("Usuário atualizado.")
            return
    print("Usuário não encontrado.")
            
# Função para remover usuários
def remover():
    print("\n--- Remover usuário ---")
    nome_busca = input("Digite o nome do usuário: ")
    for user in usuarios:
        if user["nome"].lower() == nome_busca.lower():
            usuarios.remove(user)
            print("Usuário removido.")
            return
    print("Usuário não encontrado.")

#Menu Principal
def menu():
    while True:
        print("\n=== SISTEMA DE CADASTRO ===")
        print("1 - Cadastrar usuário")
        print("2 - Listar usuários")
        print("3 - Buscar usuário")
        print("4 - Atualizar usuário")
        print("5 - Remover usuário")
        print("0 - Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar()
        elif opcao == "2":
            listar()
        elif opcao == "3":
            budcar()
        elif opcao == "4":
            atualizar()
        elif opcao == "5":
            remover()
        elif opcao == "0":
            print("Encerrando Sistema...")
            break
        else:
            print("Opção Invalida.")

menu()