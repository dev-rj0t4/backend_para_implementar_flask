from gerencia import Gerencia

gerencia = Gerencia()
 
usuario_logado = None

while not usuario_logado:
    print("LOGIN")
    email = input("Digite seu email: ")
    senha = input("Digite sua senha: ")
    
    usuario_logado = gerencia.login(email, senha)
    
    if not usuario_logado:
        print("Credenciais inválidas. Tente novamente.\n")

print(f"Bem-vindo, {usuario_logado.nome}!")

while True:
    if usuario_logado.is_admin:
        print('''
        1.Cadastrar
        2.Remover
        3.Atualizar
        4.Listar
        5.Sair
        ''')
    else:
        print('''
              6.Ver minhas informações
              5.Sair
              ''')    

    opcao = input('Escolha uma das opções acima: ')

    match opcao:
        case '1' if usuario_logado.is_admin:
            nome = input('Digite seu nome: ')
            email = input('Digite seu email: ')
            matricula = input('Digite sua matricula: ')
            senha = input('Digite sua senha: ')
            confirmarSenha = input('Confirme sua senha: ')

            if senha != confirmarSenha:
                print('As senhas estão divergentes')
            else:
                print(gerencia.cadastrarFuncionario(nome, email, matricula, senha))

        case '2' if usuario_logado.is_admin:
            nome = input('Digite o nome do funcionario que vai ser removido: ')
            print(gerencia.removerFuncionario(nome))

        case '3' if usuario_logado.is_admin:
            nome = input('Digite o nome do funcionario que vai ser atualizado: ')
            novoNome = input('Digite o novo nome: ')
            novoEmail = input('Digite o novo email: ')
            novaMatricula = input('Digite a nova matrícula: ')
            novaSenha = input('Digite a nova senha: ')
            confirmarNovaSenha = input('Confirme a nova senha: ')

            if novaSenha != confirmarNovaSenha:
                print('As senhas estão divergentes')
            else:
                print(gerencia.atualizarFuncionario(nome, novoNome, novoEmail, novaMatricula, novaSenha))

        case '4' if usuario_logado.is_admin:
            funcionarios = gerencia.listarFuncionarios()
            if not funcionarios:
                print('Nenhum funcionario no banco de dados')
            for f in funcionarios:
                print(f"ID: {f.id}, Nome: {f.nome}, Email: {f.email}, Matrícula: {f.matricula}")

        case '5':
            print('Até logo')
            break
        
        case '6':
            gerencia.verMeuPerfil(usuario_logado)
        
        
